"""영어 공용(/en/) 첫 화면·분야 앞쪽에 쓸 카드 그림 15장 (2026-12-27) — 이미 있는 그림에 맞는 것이 없는 주제만 새로 그림.
같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다름. 나머지 카드는 있는 그림을 다시 씀(build/redesign/data/_make_en.py 의 REUSE).
실행: python3 build/cards/render_en.py  (card_images.json 은 건드리지 않음)"""
import math
from lib import *
from scenes_intl import laptop, u
from scenes_mx_common3 import thermometer
from scenes_mx_common2 import kitchen_scale

SHEET = "/tmp/en_work/cards_sheet_en.png"
p = place
G = 392


def grid_card(w=330, h=250, curve=None, extra=''):
    """모눈종이 카드 + 축 + 그래프 (글자 없음)"""
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="{C["paper"]}"/>']
    for i in range(1, 8):
        s.append(f'<path d="M{-w/2+i*w/8:.0f} {-h/2+12}v{h-24}" stroke="{C["pale2"]}" stroke-width="3"/>')
    for i in range(1, 6):
        s.append(f'<path d="M{-w/2+12} {-h/2+i*h/6:.0f}h{w-24}" stroke="{C["pale2"]}" stroke-width="3"/>')
    s.append(f'<path d="M{-w/2+w/8:.0f} {-h/2+16}V{h/2-16}M{-w/2+16} {h/2-h/6:.0f}H{w/2-16}" stroke="{C["ink2"]}" stroke-width="6" stroke-linecap="round"/>')
    return ''.join(s) + (curve or '') + extra


def slope_graph():
    c = (f'<path d="M-90 60H70V-60Z" fill="{C["lav2"]}" opacity=".9"/><path d="M-90 60H70" stroke="{C["sky2"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 15"/>'
         f'<path d="M70 60V-60" stroke="{C["coral"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 15"/>'
         f'<path d="M-130 90L118 -96" stroke="{C["ind"]}" stroke-width="11" stroke-linecap="round"/>'
         f'<circle cx="-90" cy="60" r="14" fill="{C["vio"]}"/><circle cx="70" cy="-60" r="14" fill="{C["coral2"]}"/>')
    return grid_card(340, 260, c)


def exp_graph():
    pts = [(-122 + i * 24, 78 - 5 * (1.5 ** i)) for i in range(9)]
    d = 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    c = f'<path d="{d}L70 80L-122 80Z" fill="{C["lav2"]}" opacity=".75"/><path d="{d}" fill="none" stroke="{C["vio"]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    return grid_card(340, 260, c, f'<circle cx="{pts[-1][0]:.0f}" cy="{pts[-1][1]:.0f}" r="14" fill="{C["coral2"]}"/>')


def dice_col(s, col, pips=5):
    return dice(s, pips).replace(C['ind'], '#ffffff').replace(C['paper'], col)


def doubling(r=15):
    """점이 1→2→4→8 로 늘어나는 줄"""
    out = []
    cols = [C["lav"], C["ind2"], C["vio2"], C["coral"]]
    for i, n in enumerate((1, 2, 4, 8)):
        for k in range(n):
            out.append(f'<circle cx="{i*46:.0f}" cy="{-k*24:.0f}" r="{r*.74:.0f}" fill="{cols[i]}"/>')
    return ''.join(out)


def sleep_wave(w=360, h=70):
    """잠의 얕고 깊은 주기 물결"""
    seg = w / 8
    d = f'M0 0' + ''.join(f'q{seg/2:.0f} {h if i % 2 == 0 else -h} {seg:.0f} 0' for i in range(8))
    return f'<path d="{d}" fill="none" stroke="{C["sky2"]}" stroke-width="9" stroke-linecap="round"/>' + ''.join(f'<circle cx="{seg*2*i:.0f}" cy="0" r="9" fill="{C["gold"]}"/>' for i in range(5))


def bed(w=330):
    return (f'<rect x="{-w/2}" y="-130" width="18" height="130" rx="8" fill="{C["ink"]}"/><rect x="{w/2-16}" y="-86" width="16" height="86" rx="8" fill="{C["ink"]}"/>'
            f'<rect x="{-w/2+8}" y="-58" width="{w-18}" height="34" rx="12" fill="{C["paper"]}"/><rect x="{-w/2+24}" y="-88" width="84" height="38" rx="17" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="5"/>'
            f'<path d="M{-w/2+90} -52Q{-w/2+120} -96 {-w/2+170} -90H{w/2-34}q20 0 20 22v34H{-w/2+90}Z" fill="{C["ind2"]}"/><path d="M{-w/2+116} -74h{w-170}" stroke="{C["lav"]}" stroke-width="7" stroke-linecap="round"/>')


def pillar(h=170, col=None, sym=0):
    """사주 네 기둥 가운데 하나: 위아래 칸 + 기호(해·달·물방울·불꽃)"""
    col = col or C["ind2"]
    s = (f'<rect x="-36" y="{-h}" width="72" height="{h}" rx="14" fill="{col}"/><rect x="-26" y="{-h+12}" width="52" height="{h/2-18:.0f}" rx="9" fill="{C["paper"]}"/>'
         f'<rect x="-26" y="{-h/2+6:.0f}" width="52" height="{h/2-18:.0f}" rx="9" fill="{C["pale2"]}"/>')
    a = [f'<circle r="15" fill="{C["gold"]}"/>', moon(16, C["gold2"]), droplet(13, C["sky2"]), flame(36)][sym]
    b = [star(14, C["vio2"]), f'<circle r="13" fill="{C["coral"]}"/>', f'<path d="M-16 10L0 -14L16 10z" fill="{C["ind2"]}"/>', star(14, C["coral"])][sym]
    return s + p(a, 0, -h + 12 + (h / 2 - 18) / 2 + (14 if sym == 3 else 0)) + p(b, 0, -h / 2 + 6 + (h / 2 - 18) / 2)


def open_book(w=250):
    h = w * .34
    s = f'<path d="M{-w/2} {-h}Q{-w/4} {-h-26} 0 {-h+6}Q{w/4} {-h-26} {w/2} {-h}V0Q{w/4} -26 0 6Q{-w/4} -26 {-w/2} 0Z" fill="{C["ind"]}" transform="translate(0 8)"/>'
    s += f'<path d="M{-w/2+8} {-h}Q{-w/4} {-h-26} 0 {-h+6}V2Q{-w/4} -28 {-w/2+8} -4Z" fill="{C["paper"]}"/><path d="M{w/2-8} {-h}Q{w/4} {-h-26} 0 {-h+6}V2Q{w/4} -28 {w/2-8} -4Z" fill="{C["paper2"]}"/>'
    for i in range(3):
        y = -h + 14 + i * 19
        s += f'<path d="M{-w/2+26} {y}Q{-w/4} {y-18} -18 {y+4}M18 {y+4}Q{w/4} {y-18} {w/2-26} {y}" fill="none" stroke="{C["lav"]}" stroke-width="6" stroke-linecap="round"/>'
    return s


def popcorn(h=130):
    w = h * .8
    s = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="{c}"/>' for x, y, c in
                ((-34, -h, C["gold3"]), (-10, -h - 14, C["white"]), (16, -h - 10, C["gold3"]), (36, -h + 2, C["white"]), (-20, -h + 6, C["white"]), (10, -h + 8, C["gold3"])))
    s += f'<path d="M{-w/2:.0f} {-h+8}H{w/2:.0f}L{w*.36:.0f} 0H{-w*.36:.0f}Z" fill="{C["coral"]}"/>'
    for i in (-1, 0, 1):
        s += f'<path d="M{i*w*.28-7:.0f} {-h+8}h14L{i*w*.2+6:.0f} 0h-12z" fill="{C["paper"]}"/>'
    return s


def tubes():
    """시험관 꽂이"""
    s = ''
    for i, c in enumerate((C["sky"], C["vio2"], C["coral"], C["gold"])):
        x = -75 + i * 50
        s += (f'<path d="M{x-14} -130V-20a14 14 0 0 0 28 0V-130z" fill="{C["white"]}" stroke="{C["lav"]}" stroke-width="5"/>'
              f'<path d="M{x-11} {-60-i*12}V-20a11 11 0 0 0 22 0V{-60-i*12}z" fill="{c}"/>')
    return s + f'<rect x="-108" y="-88" width="216" height="16" rx="8" fill="{C["ind"]}"/><rect x="-108" y="-8" width="216" height="14" rx="7" fill="{C["ind"]}"/><path d="M-100 -80V4M100 -80V4" stroke="{C["ind"]}" stroke-width="12"/>'


def circuit():
    """건전지 – 저항 – 전구 회로"""
    w = f'<path d="M-250 0V-150H-70M70 -150H250V-60M250 60V110H-250V60" fill="none" stroke="{C["ink2"]}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
    res = f'<path d="M-70 -150l12 -24 24 48 24 -48 24 48 24 -48 24 48 8 -24" fill="none" stroke="{C["coral2"]}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
    bat = (f'<rect x="-290" y="-56" width="80" height="120" rx="14" fill="{C["ind2"]}"/><rect x="-268" y="-74" width="36" height="22" rx="6" fill="{C["ink"]}"/>'
           f'<rect x="-290" y="-20" width="80" height="26" fill="{C["gold"]}"/>')
    return w + res + bat


def code_card(w=250, h=180):
    s = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="{C["ink"]}"/>' + ''.join(f'<circle cx="{-w/2+24+i*20}" cy="{-h/2+20}" r="6" fill="{c}"/>' for i, c in enumerate((C["coral"], C["gold"], C["sky"])))
    rows = [(0, .3, C["sky"]), (1, .5, C["lav"]), (2, .36, C["pink"]), (1, .24, C["gold3"]), (0, .18, C["sky"])]
    for i, (ind, ln, c) in enumerate(rows):
        s += f'<rect x="{-w/2+24+ind*24}" y="{-h/2+44+i*25}" width="{w*ln:.0f}" height="11" rx="5.5" fill="{c}"/>'
    return s


def braces(h=120, col=None):
    col = col or C["vio"]
    d = f'M-30 {-h/2}q-22 0 -22 24v{h/2-36:.0f}q0 12 -14 12q14 0 14 12v{h/2-36:.0f}q0 24 22 24'
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round" transform="scale(-1 1)"/><circle r="8" cx="-16" fill="{C["coral"]}"/><circle r="8" cx="16" fill="{C["coral"]}"/>'


def chip(s=170):
    out = ''
    for i in range(4):
        q = -s * .33 + i * s * .22
        out += f'<path d="M{q:.0f} {-s*.68:.0f}V{s*.68:.0f}M{-s*.68:.0f} {q:.0f}H{s*.68:.0f}" stroke="{C["lav"]}" stroke-width="10" stroke-linecap="round"/>'
    return out + f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="22" fill="{C["ind"]}"/><rect x="{-s*.34:.0f}" y="{-s*.34:.0f}" width="{s*.68:.0f}" height="{s*.68:.0f}" rx="16" fill="{C["vio2"]}"/>' + sparkle(-6, 6, 40, C["white"]) + sparkle(34, -32, 17, C["gold3"])


def trophy(h=190):
    return (f'<path d="M-62 {-h+14}h-34q-4 62 54 66M62 {-h+14}h34q4 62 -54 66" fill="none" stroke="{C["gold2"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-66 {-h}H66Q66 {-h+110} 0 {-h+116}Q-66 {-h+110} -66 {-h}Z" fill="{C["gold"]}"/><rect x="-10" y="{-h+110}" width="20" height="{h-140}" fill="{C["gold2"]}"/>'
            f'<rect x="-46" y="-42" width="92" height="42" rx="10" fill="{C["ind"]}"/>' + p(star(24, C["white"]), 0, -h + 46))


def basketball(r=62):
    return (f'<circle r="{r}" fill="{C["coral"]}"/><path d="M{-r} 0H{r}M0 {-r}V{r}M{-r*.72:.0f} {-r*.7:.0f}Q{-r*.1:.0f} 0 {-r*.72:.0f} {r*.7:.0f}M{r*.72:.0f} {-r*.7:.0f}Q{r*.1:.0f} 0 {r*.72:.0f} {r*.7:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="6"/>')


def brush(l=230):
    return (f'<rect x="{-l*.5:.0f}" y="-11" width="{l*.62:.0f}" height="22" rx="10" fill="{C["vio"]}"/><rect x="{l*.08:.0f}" y="-15" width="{l*.1:.0f}" height="30" rx="6" fill="{C["gold"]}"/>'
            f'<path d="M{l*.18:.0f} -16Q{l*.34:.0f} -24 {l*.5:.0f} 0Q{l*.34:.0f} 24 {l*.18:.0f} 16Z" fill="{C["ink"]}"/>')


def name_scroll(w=300, h=190):
    """붓글씨 느낌의 획(글자 아님)과 도장이 있는 종이"""
    s = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{C["paper"]}"/><rect x="{-w/2-14}" y="{-h/2-10}" width="22" height="{h+20}" rx="11" fill="{C["ind2"]}"/><rect x="{w/2-8}" y="{-h/2-10}" width="22" height="{h+20}" rx="11" fill="{C["ind2"]}"/>'
    s += f'<path d="M-96 -30q50 -34 96 -6t84 -14" fill="none" stroke="{C["ink2"]}" stroke-width="15" stroke-linecap="round"/><path d="M-90 24q40 -22 74 0t60 -8" fill="none" stroke="{C["lav"]}" stroke-width="12" stroke-linecap="round"/>'
    return s + f'<rect x="78" y="28" width="46" height="46" rx="9" fill="{C["coral2"]}"/><circle cx="101" cy="51" r="13" fill="none" stroke="{C["paper"]}" stroke-width="5"/>'


def ruler(l=300, w=54):
    return f'<rect x="{-l/2}" y="{-w/2}" width="{l}" height="{w}" rx="8" fill="{C["gold3"]}"/>' + ''.join(
        f'<path d="M{-l/2+16+i*18} {-w/2}v{26 if i % 4 == 0 else 15}" stroke="{C["ink2"]}" stroke-width="4"/>' for i in range(int((l - 24) / 18) + 1))


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


add('/en/math/slope-calculator.html', 'en-slope', [shadow(330, G, 160), p(slope_graph(), 320, 240), p(triangle_ruler(170), 600, 300, 1, 0), p(pencil(170), 610, 120, 1, -35)], bg=0)
add('/en/math/exponential-growth-calculator.html', 'en-exponential-growth', [shadow(310, G, 160), p(exp_graph(), 300, 245), p(doubling(), 520, 370), sparkle(680, 90, 13, C["gold3"])], bg=2)
add('/en/math/dice-probability-calculator.html', 'en-dice-probability', [shadow(250, G, 120), p(dice_col(130, C['ind2']), 200, 310, 1, -8), p(dice_col(96, C['coral'], 3), 345, 332, 1, 12), p(chart_card(250, 180, 'bars'), 580, 250), sparkle(330, 130, 14, C["gold3"])], bg=4)
add('/en/health/sleep-calculator.html', 'en-sleep-cycle', [p(moon(62), 640, 110), sparkle(520, 90, 12, C["gold3"]), sparkle(720, 200, 10, C["white"]), p(sleep_wave(360, 78), 90, 130), shadow(270, G, 180), p(bed(), 270, G, 1.05), p(alarm_clock(56), 610, 320)], bg=7)
add('/en/korean-saju-calculator.html', 'en-saju', [shadow(400, G, 260)] + [p(pillar(230, c, i), 205 + i * 130, G) for i, c in enumerate((C["ind"], C["vio"], C["ind2"], C["vio2"]))] + [sparkle(120, 110, 13, C["gold3"]), sparkle(690, 90, 13, C["gold3"])], bg=6)
add('/en/chinese-zodiac-calculator.html', 'en-zodiac', [p(zodiac_wheel(150), 330, 235), p(moon(50), 610, 130), p(star(24), 560, 270), p(star(16, C["vio2"]), 670, 260), p(cloud(170), 620, 360)], bg=3, ground=False)
add('/en/home/reading-challenge-calculator.html', 'en-reading', [shadow(300, G, 180), p(open_book(300), 280, G - 20), p(books(170), 590, G), p(star(26), 280, 130), p(star(18, C["coral"]), 205, 170), p(star(18, C["vio2"]), 355, 170)], bg=1)
add('/en/home/tv-series-duration-calculator.html', 'en-tv-series', [shadow(290, G, 170), p(tv(300), 280, G), p(popcorn(150), 590, G), p(clock(46), 640, 110)], bg=5)
add('/en/science/molarity-calculator.html', 'en-lab', [shadow(270, G, 130), p(flask(230), 220, 280), p(tubes(), 510, G - 6, 1.15), p(droplet(16, C["sky2"]), 340, 130)], bg=3)
add('/en/science/ohms-law-calculator.html', 'en-circuit', [p(circuit(), 400, 245, .92), p(bulb(150), 632, 320)], bg=0, ground=False, zoom=1.05)
add('/en/tech/', 'en-code', [shadow(300, G, 170), p(laptop(300), 250, G), p(code_card(), 545, 170), p(braces(110), 610, 335)], bg=1)
add('/en/ai/', 'en-ai-chip', [p(chip(190), 280, 245), p(doc(140, 180), 560, 230, 1, 5), p(coin_stack(3), 670, G), arrow(0) if False else sparkle(440, 110, 18, C["gold"])], bg=2)
add('/en/sports/', 'en-sports', [shadow(250, G, 90), p(trophy(230), 230, G), shadow(480, G, 90), p(basketball(76), 470, G - 78), p(stopwatch(56), 660, 290)], bg=4)
add('/en/korean-name-generator.html', 'en-korean-name', [shadow(360, G, 200), p(name_scroll(340, 220), 320, 260), p(brush(240), 590, 190, 1, 125), p(ink_pot(), 640, G)], bg=6)
add('/en/convert/', 'en-units', [shadow(260, G, 160), p(kitchen_scale(230), 240, G), p(ruler(300), 540, 330, 1, -14), p(thermometer(250), 470, 285, 1, 0), p(droplet(26, C["sky2"]), 640, 170)], bg=5)

SCENES = S_
