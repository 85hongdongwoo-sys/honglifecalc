"""베트남(/vn/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 /tmp/vn_work/render_vn.py (card_images.json 은 다른 나라 담당도 쓰므로 쓰기 직전에 다시 읽어 합침)
베트남다운 새 소품(이 파일 안에만): 삿갓(논라), 연꽃, 매화(호아 마이 — 노란 꽃), 오토바이, 베트남식 커피 필터(핀)."""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, cash_register, apartment

SHEET = "/home/claude/redesign_shots/cards_sheet_vn.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def non_la(w=170, col=None):  # 삿갓(논라) — 원뿔 모자, 결 줄무늬
    col = col or C["lav"]
    h = w * .42
    rings = ''.join(f'<path d="M{-w / 2 * k:.0f} {-h * (1 - k):.0f}h{w * k:.0f}" stroke="{C["paper"]}" stroke-width="3" opacity=".6"/>' for k in (.35, .6, .85))
    return (f'<path d="M0 {-h:.0f}L{w / 2:.0f} 0Q0 18 {-w / 2:.0f} 0z" fill="{col}"/>' + rings +
            f'<path d="M{-w * .3:.0f} 4q{w * .3:.0f} 40 {w * .6:.0f} 0" stroke="{C["vio"]}" stroke-width="4" fill="none"/>')


def lotus(r=60, col=None):  # 연꽃 (분홍·보라 꽃잎, 잎 없음)
    col = col or C["pink"]
    s = []
    for a, k in ((-60, .8), (60, .8), (-30, .95), (30, .95), (0, 1.05)):
        s.append(f'<ellipse cx="0" cy="{-r * .5 * k:.0f}" rx="{r * .26:.0f}" ry="{r * .55 * k:.0f}" fill="{col if a else C["lilac"]}" transform="rotate({a})"/>')
    s.append(f'<ellipse cy="4" rx="{r * .7:.0f}" ry="{r * .16:.0f}" fill="{C["vio2"]}"/>')
    return ''.join(s)


def mai_branch(l=220):  # 매화 가지 (노란 꽃 5송이, 가지는 남색)
    pts = [(-l * .4, 10), (-l * .2, -20), (0, -36), (l * .2, -30), (l * .4, -54)]
    path = 'M%.0f %.0f' % pts[0] + ''.join('L%.0f %.0f' % q for q in pts[1:])
    fl = ''.join(place(flower(20, C["gold"], C["coral2"]), x, y - 6) for x, y in pts[1:])
    return f'<path d="{path}" stroke="{C["ink2"]}" stroke-width="8" fill="none" stroke-linecap="round"/>' + fl


def motorbike(w=210, col=None):  # 오토바이(스쿠터)
    col = col or C["vio2"]
    return (f'<circle cx="{-w * .32:.0f}" cy="-30" r="30" fill="{C["ink"]}"/><circle cx="{w * .32:.0f}" cy="-30" r="30" fill="{C["ink"]}"/>'
            f'<circle cx="{-w * .32:.0f}" cy="-30" r="11" fill="{C["lav2"]}"/><circle cx="{w * .32:.0f}" cy="-30" r="11" fill="{C["lav2"]}"/>'
            f'<path d="M{-w * .42:.0f} -44q0 -46 {w * .3:.0f} -46h{w * .1:.0f}l{w * .1:.0f} 46z" fill="{col}"/>'
            f'<path d="M{w * .08:.0f} -44l{w * .14:.0f} -70h{w * .06:.0f}l{w * .1:.0f} 70z" fill="{C["ind2"]}"/>'
            f'<rect x="{-w * .36:.0f}" y="-100" width="{w * .3:.0f}" height="20" rx="10" fill="{C["ink2"]}"/>'
            f'<path d="M{w * .2:.0f} -114h{w * .12:.0f}" stroke="{C["ink2"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="{w * .36:.0f}" cy="-92" r="9" fill="{C["gold3"]}"/>')


def phin(h=120):  # 베트남식 커피 필터 + 잔
    w = h * .7
    return (f'<rect x="{-w / 2:.0f}" y="{-h * .45:.0f}" width="{w:.0f}" height="{h * .5:.0f}" rx="10" fill="{C["paper"]}"/>'
            f'<rect x="{-w * .38:.0f}" y="{-h * .95:.0f}" width="{w * .76:.0f}" height="{h * .42:.0f}" rx="6" fill="{C["lav"]}"/>'
            f'<rect x="{-w * .55:.0f}" y="{-h * .58:.0f}" width="{w * 1.1:.0f}" height="12" rx="6" fill="{C["ind2"]}"/>'
            f'<rect x="{-w * .25:.0f}" y="{-h * 1.03:.0f}" width="{w * .5:.0f}" height="12" rx="6" fill="{C["vio"]}"/>'
            f'<rect x="{-w / 2 + 8:.0f}" y="{-h * .2:.0f}" width="{w - 16:.0f}" height="{h * .22:.0f}" rx="6" fill="{C["ink2"]}"/>'
            f'<path d="M{w / 2:.0f} {-h * .32:.0f}q30 4 0 34" stroke="{C["paper"]}" stroke-width="9" fill="none"/>')


SCENES = [
    # ---------------------------------------------------------------- lương & việc làm
    ("/vn/luong-gross-net.html", "vn-gross-net", u("vn-gross-net", [
        shadow(280, G, 110), p(receipt(130, 200), 260, 300, 1, -6), p(arrow(130, C["ind2"], 0, 20), 400, 260), p(wallet(150, 104, C["vio2"]), 560, 340, 1, 5),
        p(banknote(120, 60, C["lav"]), 560, 270, 1, -8), p(coin(20), 660, 210)], bg=0)),
    ("/vn/luong-toi-thieu-vung.html", "vn-luong-toi-thieu", u("vn-luong-toi-thieu", [
        shadow(300, G, 150), p(map_card(230, 150), 270, 300, 1, -4), p(pin(90, C["coral"]), 240, 250), p(banknote(130, 66, C["ind2"]), 500, 300, 1, 8),
        p(arrow(110, C["vio2"], -60, 18), 620, 260), shadow(520, G, 60)], bg=5)),
    ("/vn/tinh-luong-lam-them-gio.html", "vn-lam-them-gio", u("vn-lam-them-gio", [
        shadow(300, G, 130), p(building(100, 240, C["ind"], seed=3), 230, G), p(building(80, 180, C["vio"], seed=8), 320, G), p(moon(38, C["gold3"]), 420, 120),
        p(alarm_clock(64), 520, 300), p(coin_stack(4), 650, G)], bg=7)),
    ("/vn/tinh-ngay-phep-nam.html", "vn-phep-nam", u("vn-phep-nam", [
        shadow(290, G, 120), p(parasol(130), 270, G), p(suitcase(120, 150, C["vio2"]), 300, G - 4), p(calendar(140, 140, mark=(1, 1), marks2=((1, 2), (1, 3)), band=C["ind"]), 520, 300, 1, 6),
        shadow(520, G, 55), p(sun(36), 660, 140)], bg=3)),
    ("/vn/tro-cap-thoi-viec.html", "vn-thoi-viec", u("vn-thoi-viec", [
        shadow(290, G, 120), p(box(180, C["lav"]), 270, G), p(clock(46, hands=(-90, 30)), 270, 250), p(doc(120, 160, accent=C["coral"], check=True), 460, 320, 1, -6),
        shadow(460, G, 50), p(envelope(130, 86, C["vio2"]), 620, 330, 1, 8)], bg=1)),
    # ---------------------------------------------------------------- thuế
    ("/vn/thue-thu-nhap-ca-nhan.html", "vn-thue-tncn", u("vn-thue-tncn", [
        shadow(300, G, 140), p(stairs(5, 240, 160, C["ind2"], down=False), 290, G), p(receipt(110, 170), 500, 310, 1, 6), shadow(500, G, 50),
        p(coin(22), 620, 250), p(coin(18), 660, 300)], bg=4)),
    ("/vn/thue-gtgt.html", "vn-vat", u("vn-vat", [
        shadow(300, G, 140), p(cash_register(220), 290, G), p(tag(120, 76, C["coral"]), 490, 240, 1, -14), p(pie(70, (.9, .1), (C["ind2"], C["coral"])), 620, 300),
        shadow(620, G, 45)], bg=6)),
    ("/vn/thue-chuyen-nhuong-bat-dong-san.html", "vn-thue-bds", u("vn-thue-bds", [
        shadow(290, G, 130), p(house(200, roof=C["vio"]), 270, G), p(key_icon(), 430, 230, 1, -20), p(doc(130, 170, accent=C["ind2"]), 570, 320, 1, 6),
        p(seal(26), 600, 360), shadow(570, G, 50)], bg=2)),
    ("/vn/thue-chuyen-nhuong-chung-khoan.html", "vn-thue-chung-khoan", u("vn-thue-chung-khoan", [
        shadow(300, G, 140), p(chart_card(230, 160, "line", "up", C["lav"]), 290, 290, 1, -3), p(receipt(90, 140), 490, 310, 1, 8), shadow(490, G, 45),
        p(coin(24), 610, 320), p(coin(18), 650, 270)], bg=0)),
    ("/vn/thue-thua-ke-qua-tang.html", "vn-thue-thua-ke", u("vn-thue-thua-ke", [
        shadow(290, G, 120), p(gift(150, C["vio2"], C["lav2"]), 270, G - 4), p(scroll_diploma(180), 470, 290, .9, -6), p(coin_stack(3), 640, G),
        p(star(14, C["gold3"]), 640, 180)], bg=5)),
    # ---------------------------------------------------------------- bảo hiểm & trợ cấp
    ("/vn/tinh-luong-huu.html", "vn-luong-huu", u("vn-luong-huu", [
        shadow(300, G, 130), p(shield(190, C["ind"]), 270, 300), p(calendar(130, 130, mark=(3, 3), band=C["vio2"]), 450, 300, 1, -5), shadow(450, G, 50),
        p(coin_stack(5), 610, G), p(sun(34), 650, 130)], bg=3)),
    ("/vn/tro-cap-thai-san.html", "vn-thai-san", u("vn-thai-san", [
        shadow(290, G, 110), p(lotus(110), 270, 320), p(heart(32, C["pink"]), 270, 150), p(calendar(140, 140, mark=(0, 1), marks2=((0, 2), (0, 3), (1, 0)), band=C["ind2"]), 480, 300, 1, 5),
        shadow(480, G, 55), p(banknote(110, 56, C["vio2"]), 640, 330, 1, -8)], bg=6)),
    ("/vn/tro-cap-that-nghiep.html", "vn-that-nghiep", u("vn-that-nghiep", [
        shadow(290, G, 110), p(umbrella(130, C["vio2"]), 290, 250), p(briefcase(150, 104, C["lav"]), 290, G - 6), p(coin_stack(4), 500, G),
        p(cloud(130, C["lav2"]), 600, 150), p(droplet(14, C["sky"]), 580, 220), p(droplet(12, C["sky"]), 630, 240)], bg=7)),
    ("/vn/benefits/", "vn-che-do-ho-tro", u("vn-che-do-ho-tro", [
        shadow(300, G, 130), p(family(), 280, G), p(box(130, C["ind2"]), 460, G), p(heart(30, C["coral"]), 460, 250), p(shield(110, C["vio2"]), 620, 300), shadow(620, G, 45)], bg=1)),
    # ---------------------------------------------------------------- nhà đất
    ("/vn/lai-vay-mua-nha.html", "vn-vay-mua-nha", u("vn-vay-mua-nha", [
        shadow(300, G, 140), p(apartment(150, 240), 250, G), p(calendar(130, 130, mark=(2, 1), band=C["vio"]), 440, 300, 1, 5), shadow(440, G, 50),
        p(stairs(4, 150, 110, C["lav"], down=True), 620, G)], bg=4)),
    ("/vn/money/tinh-tien-tra-truoc-mua-nha.html", "vn-tra-truoc-nha", u("vn-tra-truoc-nha", [
        shadow(290, G, 130), p(house(190, roof=C["ind2"]), 270, G), p(pie(80, (.3, .7), (C["coral"], C["lav"])), 470, 280), p(piggy(130, C["vio2"]), 630, G - 10)], bg=2)),
    # ---------------------------------------------------------------- tiết kiệm
    ("/vn/lai-tiet-kiem.html", "vn-lai-tiet-kiem", u("vn-lai-tiet-kiem", [
        shadow(300, G, 140), p(bank(200), 280, G), p(piggy(150, C["vio2"]), 500, G - 12), p(coin(22), 540, 230), p(coin(18), 580, 200), p(coin_stack(3), 660, G)], bg=0)),
    ("/vn/tinh-lai-kep.html", "vn-lai-kep", u("vn-lai-kep", [
        shadow(320, G, 160), p(snowball_curve(300, 190), 320, 300), p(hourglass(140, C["vio2"]), 600, 300), shadow(600, G, 45)], bg=6)),
    ("/vn/tiet-kiem-muc-tieu.html", "vn-tiet-kiem-muc-tieu", u("vn-tiet-kiem-muc-tieu", [
        shadow(300, G, 120), p(target(100), 290, 270), p(dart(130), 330, 240, 1, -30), p(jar(160, C["gold"], .45), 520, G), p(coin(20), 640, 300)], bg=3)),
    ("/vn/quy-du-phong.html", "vn-quy-du-phong", u("vn-quy-du-phong", [
        shadow(300, G, 120), p(lifebuoy(90), 270, 280), p(jar(180, C["gold"], .7), 470, G), p(umbrella(80, C["ind2"]), 620, 250), shadow(620, G, 40)], bg=5)),
    ("/vn/tinh-tien-nghi-huu.html", "vn-tien-nghi-huu", u("vn-tien-nghi-huu", [
        shadow(300, G, 130), p(non_la(190, C["lav"]), 280, 330), p(hourglass(150, C["ind2"]), 460, 300), p(coin_stack(6), 620, G), p(sun(36), 640, 130)], bg=1)),
    ("/vn/tinh-lam-phat.html", "vn-lam-phat", u("vn-lam-phat", [
        shadow(290, G, 120), p(cart(200), 290, G), p(balloon(50, C["coral"]), 480, 170), p(arrow(120, C["vio2"], -50, 18), 560, 290), p(tag(100, 64, C["lav"]), 640, 210, 1, 14)], bg=7)),
    # ---------------------------------------------------------------- vay & chi tiêu
    ("/vn/tinh-tien-tra-gop.html", "vn-tra-gop", u("vn-tra-gop", [
        shadow(290, G, 120), p(credit_card(180, 110, C["ind2"]), 280, 300, 1, -8), p(calendar(130, 130, mark=(0, 0), marks2=((0, 1), (0, 2), (0, 3)), band=C["vio"]), 480, 300, 1, 6),
        shadow(480, G, 50), p(coin_stack(3), 640, G)], bg=2)),
    ("/vn/chia-thu-nhap-50-30-20.html", "vn-50-30-20", u("vn-50-30-20", [
        shadow(320, G, 160), p(pie(100, (.5, .3, .2), (C["ind"], C["vio2"], C["coral"])), 260, 270), p(jar(120, C["ind"], .7), 440, G), p(jar(120, C["vio2"], .5), 540, G),
        p(jar(120, C["coral"], .35), 640, G)], bg=4)),
    # ---------------------------------------------------------------- xe & xăng
    ("/vn/tinh-chi-phi-xang.html", "vn-chi-phi-xang", u("vn-chi-phi-xang", [
        shadow(300, G, 150), p(motorbike(230), 300, G), p(fuel_pump(180), 540, G), p(droplet(24, C["vio2"]), 640, 220), p(coin(18), 660, 300)], bg=0)),
    # ---------------------------------------------------------------- tiện ích
    ("/vn/doi-ngay-am-duong.html", "vn-am-duong", u("vn-am-duong", [
        shadow(300, G, 120), p(moon(56, C["gold3"]), 260, 170), p(calendar(170, 170, mark=(1, 2), band=C["coral"]), 300, 310, 1, -4), shadow(300, G, 70),
        p(mai_branch(220), 520, 230), p(lantern(130, C["coral"]), 640, 270)], bg=3)),
    ("/vn/tinh-so-ngay-giua-hai-ngay.html", "vn-so-ngay", u("vn-so-ngay", [
        shadow(260, G, 80), p(calendar(140, 140, mark=(0, 1), band=C["ind2"]), 240, 300, 1, -6), p(arrow(140, C["vio2"], 0, 18), 400, 300),
        shadow(560, G, 80), p(calendar(140, 140, mark=(3, 2), band=C["vio"]), 560, 300, 1, 6)], bg=6)),
    ("/vn/tinh-tien-dien-thiet-bi.html", "vn-tien-dien-thiet-bi", u("vn-tien-dien-thiet-bi", [
        shadow(300, G, 140), p(tv(220), 280, 300), p(bulb(150, C["gold3"]), 490, 280), p(plug(110), 630, 300, 1, 20), p(bolt(70, C["vio2"]), 640, 160)], bg=5)),
    ("/vn/tinh-chi-phi-du-lich.html", "vn-du-lich", u("vn-du-lich", [
        shadow(290, G, 130), p(map_card(220, 140), 280, 300, 1, 4), p(plane(1.1, C["ind2"]), 460, 150), p(non_la(150, C["lilac"]), 500, 340), p(suitcase(110, 140, C["vio2"]), 650, G - 4)], bg=1)),
    ("/vn/dem-nguoc-giang-sinh.html", "vn-giang-sinh", u("vn-giang-sinh", [
        shadow(300, G, 120), p(xmas_tree(230), 290, G), p(gift(100, C["coral"], C["lav2"]), 450, G - 4), p(gift(80, C["ind2"], C["gold3"]), 540, G - 4),
        p(star(16, C["white"]), 640, 140), p(star(10, C["white"]), 600, 200)], bg=7)),
    # ---------------------------------------------------------------- thi cử
    ("/vn/tinh-diem-xet-tot-nghiep-thpt.html", "vn-xet-tot-nghiep", u("vn-xet-tot-nghiep", [
        shadow(300, G, 130), p(scales(230, -6, 150), 300, G), p(exam_sheet(80, 105), 225, 245, .9, -6), p(books(110), 375, 245, .8), p(grad_cap(150), 600, 280),
        shadow(600, G, 50)], bg=4)),
    ("/vn/diem-can-de-do-tot-nghiep.html", "vn-diem-can-de-do", u("vn-diem-can-de-do", [
        shadow(300, G, 150), p(mountain_flag(260), 300, G), p(ladder(200), 500, G, .9, 8), p(answer_card(120, 150), 640, 320, 1, 8), shadow(640, G, 45)], bg=2)),
    ("/vn/tinh-diem-xet-tuyen-dai-hoc.html", "vn-xet-tuyen", u("vn-xet-tuyen", [
        shadow(300, G, 140), p(books(200), 280, G), p(chart_card(170, 130, "bars", "up", C["lav"]), 470, 290, 1, 4), shadow(470, G, 60), p(grad_cap(140), 640, 250)], bg=0)),
    ("/vn/diem-uu-tien-xet-tuyen.html", "vn-diem-uu-tien", u("vn-diem-uu-tien", [
        shadow(300, G, 140), p(map_card(210, 140), 280, 300, 1, -3), p(pin(100, C["vio2"]), 300, 250), p(star(40, C["gold"]), 480, 230), p(grad_cap(140), 610, 320),
        shadow(610, G, 50)], bg=5)),
    # ---------------------------------------------------------------- sức khỏe & mang thai
    ("/vn/tinh-bmi.html", "vn-bmi", u("vn-bmi", [
        shadow(300, G, 120), p(person(190, C["ind2"]), 280, G), p(meter(80), 470, 290), p(heart(32, C["coral"]), 620, 250), p(pulse_line(160, C["vio2"]), 620, 340)], bg=3)),
    ("/vn/tinh-ngay-du-sinh.html", "vn-ngay-du-sinh", u("vn-ngay-du-sinh", [
        shadow(290, G, 120), p(calendar(160, 160, mark=(3, 1), band=C["vio2"]), 280, 300, 1, -5), shadow(280, G, 65), p(moon(40, C["gold3"]), 470, 160),
        p(heart(40, C["pink"]), 480, 300), p(flower(40, C["lilac"], C["gold"]), 630, 320)], bg=6)),
    # ---------------------------------------------------------------- toán & trắc nghiệm
    ("/vn/percentage-calculator.html", "vn-phan-tram", u("vn-phan-tram", [
        shadow(300, G, 130), p(pie(100, (.25, .75), (C["coral"], C["ind2"])), 280, 270), p(tag(130, 80, C["vio2"]), 480, 250, 1, 10), p(calculator(110, 150), 630, 330, 1, -6),
        shadow(630, G, 45)], bg=1)),
    ("/vn/scientific-calculator.html", "vn-may-tinh-khoa-hoc", u("vn-may-tinh-khoa-hoc", [
        shadow(300, G, 120), p(calculator(150, 200), 290, 310, 1, -5), p(atom(70), 480, 230), p(compass_tool(), 620, 320), shadow(620, G, 50)], bg=7)),
    ("/vn/fraction-calculator.html", "vn-phan-so", u("vn-phan-so", [
        shadow(300, G, 130), p(pie(90, (.375, .375, .25), (C["ind"], C["vio2"], C["lav"])), 270, 270), p(pie(60, (.5, .5), (C["coral"], C["lav2"])), 460, 300),
        p(triangle_ruler(150), 620, 330)], bg=4)),
    ("/vn/test-iq-mien-phi.html", "vn-test-iq", u("vn-test-iq", [
        shadow(300, G, 120), p(bulb(180, C["gold3"]), 290, 300), p(word_blocks(200, 140), 500, 320), p(star(18, C["vio2"]), 640, 150), p(magnifier(46), 650, 260, 1, -20)], bg=2)),
    ("/vn/trac-nghiem-mbti.html", "vn-mbti", u("vn-mbti", [
        shadow(300, G, 130), p(cycle_ring(110), 300, 260), p(clipboard(140, 180), 520, 320, 1, 6), shadow(520, G, 55), p(heart(26, C["pink"]), 650, 220)], bg=5)),
    ("/vn/home/ty-le-pha-ca-phe.html", "vn-pha-ca-phe", u("vn-pha-ca-phe", [
        shadow(300, G, 110), p(phin(170), 300, G), p(scales(150, 0, 90), 500, G, .9), p(droplet(20, C["ind2"]), 620, 240), p(clock(40, hands=(-40, 80)), 650, 330)], bg=0)),
]
