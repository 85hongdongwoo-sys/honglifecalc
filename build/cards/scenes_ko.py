"""한국(/ko/) 카드 그림 (2026-12-27) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음.
그림 만들기: python3 build/cards/render.py scenes_ko 는 card_images.json 을 바꾸므로, 그림만 만들 때는 render.render() 를 부른다."""
from lib import *
from scenes_intl import laptop

SHEET = "/home/claude/redesign_shots/cards_sheet_ko.png"
COLS = 5
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def plate(r=110):
    return (f'<circle r="{r}" fill="{C["paper"]}"/><circle r="{r*.74:.0f}" fill="{C["pale2"]}"/>'
            f'<path d="M0 0L0 {-r*.62:.0f}A{r*.62:.0f} {r*.62:.0f} 0 0 1 {r*.54:.0f} {r*.31:.0f}z" fill="{C["coral"]}"/>'
            f'<path d="M0 0L{r*.54:.0f} {r*.31:.0f}A{r*.62:.0f} {r*.62:.0f} 0 0 1 {-r*.54:.0f} {r*.31:.0f}z" fill="{C["gold3"]}"/>'
            f'<path d="M0 0L{-r*.54:.0f} {r*.31:.0f}A{r*.62:.0f} {r*.62:.0f} 0 0 1 0 {-r*.62:.0f}z" fill="{C["vio2"]}"/>')


def fork(h=190):
    return (f'<rect x="-6" y="-20" width="12" height="{h*.6:.0f}" rx="6" fill="{C["ink"]}"/>'
            f'<path d="M-22 {-h*.45:.0f}v46q0 24 22 24t22 -24v-46M0 {-h*.45:.0f}v60" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>')


def onggi(w=190):  # 김장독
    return (f'<ellipse cx="0" cy="-168" rx="{w*.34:.0f}" ry="15" fill="{C["ink"]}"/><rect x="-12" y="-196" width="24" height="20" rx="8" fill="{C["ink"]}"/>'
            f'<path d="M{-w*.3:.0f} -160C{-w*.62:.0f} -120 {-w*.56:.0f} -30 {-w*.27:.0f} 0H{w*.27:.0f}C{w*.56:.0f} -30 {w*.62:.0f} -120 {w*.3:.0f} -160z" fill="{C["ind"]}"/>'
            f'<path d="M{-w*.48:.0f} -92Q0 -66 {w*.48:.0f} -92" fill="none" stroke="{C["lav"]}" stroke-width="8"/>'
            f'<path d="M{-w*.36:.0f} -132q-18 26 -16 56" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="10" stroke-linecap="round"/>')


def chili(s=1):
    return (f'<path d="M0 -60C34 -50 30 20 -26 62C-6 14 -28 -30 0 -60z" fill="{C["coral2"]}"/><path d="M0 -58q4 -20 18 -26" fill="none" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>')


def ring(r=60, col=None):
    return f'<circle r="{r}" fill="none" stroke="{col or C["gold"]}" stroke-width="16"/><path d="M{-r*.6:.0f} {-r*.6:.0f}a{r*.85:.0f} {r*.85:.0f} 0 0 1 {r*.7:.0f} -{r*.24:.0f}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="5" stroke-linecap="round"/>'


def gamepad(w=230):
    h = w * .5
    return (f'<path d="M{-w*.3:.0f} {-h*.5:.0f}H{w*.3:.0f}C{w*.5:.0f} {-h*.5:.0f} {w*.6:.0f} {h*.6:.0f} {w*.42:.0f} {h*.6:.0f}C{w*.3:.0f} {h*.6:.0f} {w*.28:.0f} {h*.2:.0f} {w*.16:.0f} {h*.2:.0f}H{-w*.16:.0f}C{-w*.28:.0f} {h*.2:.0f} {-w*.3:.0f} {h*.6:.0f} {-w*.42:.0f} {h*.6:.0f}C{-w*.6:.0f} {h*.6:.0f} {-w*.5:.0f} {-h*.5:.0f} {-w*.3:.0f} {-h*.5:.0f}z" fill="{C["ind"]}"/>'
            f'<path d="M{-w*.26-9:.0f} {-h*.3:.0f}h18v16h16v18h-16v16h-18v-16h-16v-18h16z" fill="{C["paper"]}"/>'
            f'<circle cx="{w*.22:.0f}" cy="{-h*.2:.0f}" r="12" fill="{C["coral"]}"/><circle cx="{w*.32:.0f}" cy="{h*.02:.0f}" r="12" fill="{C["gold"]}"/>')


def board(n=3, s=210, fill=()):  # 숫자판 모양(글자 없음)
    c = s / n
    o = [f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="14" fill="{C["paper"]}"/>']
    for r in range(n):
        for k in range(n):
            col = fill[(r * n + k) % len(fill)]
            o.append(f'<rect x="{-s/2+k*c+6:.0f}" y="{-s/2+r*c+6:.0f}" width="{c-12:.0f}" height="{c-12:.0f}" rx="8" fill="{col}"/>')
    return ''.join(o)


def goban(s=230):
    o = [f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="14" fill="{C["gold3"]}"/>']
    st = s / 6
    for i in range(1, 6):
        q = -s / 2 + i * st
        o.append(f'<path d="M{-s/2+st*.6:.0f} {q:.0f}H{s/2-st*.6:.0f}M{q:.0f} {-s/2+st*.6:.0f}V{s/2-st*.6:.0f}" stroke="{C["ink2"]}" stroke-width="3"/>')
    for r, k, b in [(1, 1, 1), (2, 2, 1), (3, 3, 1), (4, 4, 1), (2, 3, 0), (3, 2, 0), (1, 3, 0), (4, 2, 0)]:
        o.append(f'<circle cx="{-s/2+k*st:.0f}" cy="{-s/2+r*st:.0f}" r="{st*.4:.0f}" fill="{C["ink"] if b else C["white"]}"/>')
    return ''.join(o)


def flask(h=170):
    return (f'<path d="M-20 {-h}h40v{h*.36:.0f}l{h*.32:.0f} {h*.5:.0f}q10 {h*.14:.0f} -18 {h*.14:.0f}h{-h*.64-4:.0f}q-28 0 -18 {-h*.14:.0f}l{h*.32:.0f} {-h*.5:.0f}z" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{-h*.29:.0f} {-h*.36:.0f}h{h*.58:.0f}l{h*.14:.0f} {h*.22:.0f}q6 {h*.1:.0f} -14 {h*.1:.0f}h{-h*.7:.0f}q-20 0 -14 {-h*.1:.0f}z" fill="{C["vio2"]}"/>'
            f'<circle cx="-10" cy="{-h*.2:.0f}" r="8" fill="{C["lav2"]}"/><circle cx="18" cy="{-h*.27:.0f}" r="6" fill="{C["lav2"]}"/><rect x="-28" y="{-h-8}" width="56" height="14" rx="7" fill="{C["ink"]}"/>')


def magnet():
    return (f'<path d="M-56 -60V10A56 56 0 0 0 56 10V-60H20V10A20 20 0 0 1 -20 10V-60z" fill="{C["coral2"]}"/><rect x="-56" y="-76" width="36" height="26" fill="{C["lav2"]}"/><rect x="20" y="-76" width="36" height="26" fill="{C["lav2"]}"/>')


def shoe(w=210):
    return (f'<path d="M{-w/2:.0f} -20C{-w/2:.0f} -62 {-w*.44:.0f} -88 {-w*.36:.0f} -88C{-w*.24:.0f} -66 {-w*.1:.0f} -72 {-w*.04:.0f} -84C{w*.08:.0f} -46 {w*.3:.0f} -52 {w*.44:.0f} -40Q{w*.52:.0f} -32 {w*.5:.0f} -18z" fill="{C["ind"]}"/>'
            f'<rect x="{-w*.52:.0f}" y="-22" width="{w*1.04:.0f}" height="22" rx="11" fill="{C["paper"]}"/><path d="M{-w*.02:.0f} -70l24 -12M{w*.06:.0f} -56l24 -12" stroke="{C["white"]}" stroke-width="7" stroke-linecap="round"/><path d="M{-w*.4:.0f} -40q{w*.2:.0f} 14 {w*.42:.0f} -6" fill="none" stroke="{C["coral"]}" stroke-width="9" stroke-linecap="round"/>')


def server(w=120, h=190):
    o = [f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="12" fill="{C["ink2"]}"/>']
    for i in range(3):
        y = -h + 14 + i * (h - 20) / 3
        o.append(f'<rect x="{-w/2+12}" y="{y:.0f}" width="{w-24}" height="{(h-20)/3-10:.0f}" rx="7" fill="{C["ind2"]}"/><circle cx="{-w/2+28}" cy="{y+(h-20)/6-5:.0f}" r="7" fill="{C["gold"]}"/><rect x="{-w/2+46}" y="{y+(h-20)/6-9:.0f}" width="{w-72}" height="8" rx="4" fill="{C["lav2"]}"/>')
    return ''.join(o)


def ruler(w=230, h=56):
    t = ''.join(f'<path d="M{-w/2+16+i*18:.0f} {-h/2}v{22 if i%3==0 else 13}" stroke="{C["ink"]}" stroke-width="4"/>' for i in range(int((w - 20) / 18)))
    return f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{C["gold3"]}"/>' + t


def thermo(h=190):
    return (f'<rect x="-17" y="{-h}" width="34" height="{h-30}" rx="17" fill="{C["paper"]}"/><circle cy="-28" r="30" fill="{C["paper"]}"/><circle cy="-28" r="20" fill="{C["coral2"]}"/><rect x="-7" y="{-h*.68:.0f}" width="14" height="{h*.6:.0f}" rx="7" fill="{C["coral2"]}"/>')


def chip(s=170):
    o = []
    for i in range(4):
        q = -s * .3 + i * s * .2
        o.append(f'<path d="M{q:.0f} {-s/2-18:.0f}V{s/2+18:.0f}M{-s/2-18:.0f} {q:.0f}H{s/2+18:.0f}" stroke="{C["lav"]}" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="20" fill="{C["ind"]}"/><rect x="{-s*.32:.0f}" y="{-s*.32:.0f}" width="{s*.64:.0f}" height="{s*.64:.0f}" rx="14" fill="{C["vio2"]}"/>')
    return ''.join(o) + sparkle(0, 0, s * .26, C["white"])


def flag_golf(h=210):
    return (f'<ellipse cx="0" cy="0" rx="120" ry="18" fill="{C["lav"]}"/><ellipse cx="0" cy="-2" rx="22" ry="7" fill="{C["ink"]}"/><rect x="-4" y="{-h}" width="8" height="{h}" fill="{C["ink"]}"/><path d="M4 {-h}L86 {-h+30}L4 {-h+60}z" fill="{C["coral2"]}"/>')


def passport(w=140, h=190):
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["ink2"]}"/><circle cy="-22" r="36" fill="none" stroke="{C["gold"]}" stroke-width="6"/><path d="M-36 -22H36M0 -58q-26 36 0 72M0 -58q26 36 0 72" fill="none" stroke="{C["gold"]}" stroke-width="4"/>'
            f'<rect x="-34" y="44" width="68" height="9" rx="4" fill="{C["gold3"]}"/><rect x="-22" y="62" width="44" height="8" rx="4" fill="{C["gold3"]}" opacity=".7"/>')


def megaphone():
    return (f'<path d="M-40 -26L80 -78V78L-40 26z" fill="{C["ind"]}"/><rect x="-82" y="-28" width="46" height="56" rx="12" fill="{C["vio2"]}"/><ellipse cx="80" cy="0" rx="18" ry="78" fill="{C["lav2"]}"/><path d="M-58 28l14 58h26l-12 -58z" fill="{C["ink"]}"/>'
            f'<path d="M122 -40l34 -20M128 0h38M122 40l34 20" stroke="{C["coral"]}" stroke-width="10" stroke-linecap="round"/>')


SCENES = [
    ("/ko/calorie.html", "ko-calorie", u("ko-calorie", [shadow(330, G, 130), p(plate(118), 330, 270), p(fork(200), 520, 280), p(star(18), 640, 170), p(heart(26), 630, 300)] if 'heart' in globals() else [shadow(330, G, 130), p(plate(118), 330, 270), p(fork(200), 520, 280), p(star(18), 640, 170)], bg=6)),
    ("/ko/kimjang.html", "ko-kimjang", u("ko-kimjang", [shadow(320, G, 130), p(onggi(210), 320, G), shadow(530, G, 60), p(chili(), 510, 310, 1.1, 10), p(chili(), 590, 325, .9, -14)], bg=2)),
    ("/ko/couple-dday.html", "ko-couple", u("ko-couple", [shadow(330, G, 130), p(ring(70), 290, 300), p(ring(70, C["lav"]), 385, 300), p(calendar(120, 120, mark=(2, 1), band=C["pink"]), 590, 300, 1, 6), shadow(590, G, 60)], bg=6)),
    ("/ko/games/", "ko-games", u("ko-games", [shadow(330, G, 150), p(gamepad(270), 330, 290), p(star(26), 560, 190), p(star(18, C["lav"]), 640, 270), p(star(20), 590, 340)], bg=3)),
    ("/ko/games/sudoku.html", "ko-sudoku", u("ko-sudoku", [shadow(330, G, 130), p(board(3, 230, (C["lav2"], C["ind2"], C["lav2"], C["pale2"], C["vio2"], C["coral"], C["ind2"], C["lav2"], C["pale2"])), 330, 268), p(pencil(170), 560, 290, 1, 20)] if 'pencil' in globals() else [p(board(3, 230, (C["lav2"], C["ind2"])), 330, 268)], bg=0)),
    ("/ko/games/omok.html", "ko-omok", u("ko-omok", [shadow(330, G, 130), p(goban(240), 330, 265), shadow(580, G, 70), p(f'<circle r="34" fill="{C["ink"]}"/>', 545, 352), p(f'<circle r="34" fill="{C["white"]}"/>', 625, 352)], bg=4)),
    ("/ko/science/", "ko-science", u("ko-science", [shadow(300, G, 110), p(flask(230), 300, G - 8), shadow(520, G, 80), p(magnet(), 520, 316), p(star(16, C["lav"]), 640, 210)], bg=5)),
    ("/ko/health/", "ko-run", u("ko-run", [shadow(320, G, 160), p(shoe(270), 320, G - 4), p(stopwatch(66), 580, 290), shadow(580, G, 60)], bg=1)),
    ("/ko/tech/", "ko-network", u("ko-network", [p(f'<path d="M250 300H560" stroke="{C["lav"]}" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round"/>', 0, 0), shadow(240, G, 80), p(server(130, 220), 240, G), shadow(560, G, 110), p(laptop(220), 560, G)], bg=0)),
    ("/ko/convert/", "ko-units", u("ko-units", [shadow(300, G, 130), p(ruler(280, 64), 310, 300, 1, -18), shadow(560, G, 60), p(thermo(220), 560, G)], bg=5)),
    ("/ko/ai/", "ko-ai", u("ko-ai", [shadow(320, G, 130), p(chip(180), 320, 260), p(coin(28), 560, 220), p(coin(28), 610, 300), p(star(18), 520, 330)], bg=7)),
    ("/ko/sports/", "ko-golf", u("ko-golf", [shadow(320, G, 150), p(flag_golf(250), 320, G - 8), p(f'<circle r="26" fill="{C["white"]}"/><circle cx="-8" cy="-6" r="3" fill="{C["lav"]}"/><circle cx="6" cy="-10" r="3" fill="{C["lav"]}"/><circle cx="2" cy="4" r="3" fill="{C["lav"]}"/>', 560, 362), shadow(560, G, 40)], bg=3)),
    ("/ko/download/", "ko-download", u("ko-download", [shadow(370, G, 170), p(laptop(300), 370, G), p(f'<path d="M0 -60V20M-34 -12L0 24L34 -12" fill="none" stroke="{C["coral2"]}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>', 620, 260), p(star(16), 640, 160)], bg=2)),
    ("/ko/visa-free.html", "ko-passport", u("ko-passport", [shadow(300, G, 100), p(passport(160, 220), 300, 270, 1, -6), shadow(530, G, 90), p(calendar(150, 150, mark=(1, 3), band=C["vio"]), 530, 300, 1, 6)], bg=4)),
    ("/ko/biz/", "ko-marketing", u("ko-marketing", [shadow(330, G, 130), p(megaphone(), 320, 270, 1.1, -8), shadow(600, G, 60), p(coin_stack(4), 600, G)], bg=6)),
]
