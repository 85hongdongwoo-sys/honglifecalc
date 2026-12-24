"""화산 지도 9쪽 카드 그림 (2026-12-25) — 글자·숫자·얼굴 없음, 남보라·보라·하늘·산호·금색만(갈색·초록 없음), 쪽마다 그 나라 화산다운 모습.
us: 하와이 순상화산(용암 줄기) + 눈 덮인 캐스케이드 원뿔 · ca: 평평한 꼭대기 투야 + 빙하 봉우리 + 오로라 띠 · ph: 마욘 같은 원뿔 + 호수 속 탈 섬 + 야자수
nz: 분화구 호수가 있는 루아페후 + 김 오르는 지열 + 코루 무늬 · in: 바다 위 배런 섬 + 배 · en: 원뿔이 꽂힌 지구본 + 고리
jp: 후지산(눈 모자) + 붉은 해 + 구름 · zh: 꼭대기 칼데라 호수(천지) + 다섯 호수 · tr: 아라라트 큰·작은 봉우리 + 요정 굴뚝 + 열기구
python3 build/cards/render.py scenes_volcano   (card_images.json 은 다른 나라 담당도 쓰므로 render.py 가 쓰기 직전에 읽어 합침)"""
import math
from lib import *
from scenes_ph import palm, waves, banca
from scenes_nz import koru

SHEET = "/tmp/vwork/cards_sheet_volcano.png"
COLS = 3
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def cone(w=300, h=200, col=None, snow=True, plume=False, glow=False):  # 원뿔 화산: 눈 모자, 분화구, 연기
    col = col or C["lav"]
    t = w * .07
    out = f'<path d="M{-w / 2:.0f} 0Q{-w * .22:.0f} {-h * .35:.0f} {-t:.0f} {-h:.0f}H{t:.0f}Q{w * .22:.0f} {-h * .35:.0f} {w / 2:.0f} 0z" fill="{col}"/>'
    out += f'<path d="M{-w * .06:.0f} {-h * .2:.0f}Q{-w * .2:.0f} {-h * .08:.0f} {-w * .34:.0f} 0" fill="none" stroke="{C["white"]}" stroke-width="5" opacity=".35"/>'
    if snow:
        out += (f'<path d="M{-w * .2:.0f} {-h * .62:.0f}Q{-w * .1:.0f} {-h * .86:.0f} {-t:.0f} {-h:.0f}H{t:.0f}Q{w * .1:.0f} {-h * .86:.0f} {w * .2:.0f} {-h * .62:.0f}'
                f'l{-w * .06:.0f} {h * .06:.0f}l{-w * .05:.0f} {-h * .05:.0f}l{-w * .05:.0f} {h * .07:.0f}l{-w * .05:.0f} {-h * .06:.0f}l{-w * .05:.0f} {h * .05:.0f}z" fill="{C["white"]}"/>')
    if glow:
        out += f'<path d="M{-t * .7:.0f} {-h:.0f}Q0 {-h * .9:.0f} {t * .7:.0f} {-h:.0f}z" fill="{C["coral2"]}"/>'
    if plume:
        out += ''.join(f'<circle cx="{dx:.0f}" cy="{-h - dy:.0f}" r="{r:.0f}" fill="{C["paper2"]}" opacity="{o}"/>'
                       for dx, dy, r, o in ((0, 20, 22, .95), (18, 50, 28, .9), (44, 82, 34, .85), (80, 108, 30, .75)))
    return out


def shield_v(w=360, h=90, col=None):  # 넓고 낮은 순상화산 + 흘러내리는 용암
    col = col or C["ind2"]
    out = f'<path d="M{-w / 2:.0f} 0Q{-w * .3:.0f} {-h * .9:.0f} {-w * .06:.0f} {-h:.0f}H{w * .06:.0f}Q{w * .3:.0f} {-h * .9:.0f} {w / 2:.0f} 0z" fill="{col}"/>'
    out += f'<path d="M{w * .02:.0f} {-h:.0f}q{w * .05:.0f} {h * .3:.0f} {-w * .02:.0f} {h * .55:.0f}t{w * .06:.0f} {h * .45:.0f}" fill="none" stroke="{C["coral2"]}" stroke-width="12" stroke-linecap="round"/>'
    out += f'<path d="M{w * .02:.0f} {-h:.0f}q{w * .05:.0f} {h * .3:.0f} {-w * .02:.0f} {h * .55:.0f}t{w * .06:.0f} {h * .45:.0f}" fill="none" stroke="{C["gold"]}" stroke-width="4" stroke-linecap="round"/>'
    out += f'<ellipse cx="0" cy="{-h:.0f}" rx="{w * .07:.0f}" ry="7" fill="{C["coral"]}"/>'
    return out


def tuya(w=260, h=120, col=None):  # 얼음 밑에서 터진 평평한 꼭대기 화산
    col = col or C["vio2"]
    return (f'<path d="M{-w / 2:.0f} 0L{-w * .3:.0f} {-h:.0f}H{w * .3:.0f}L{w / 2:.0f} 0z" fill="{col}"/>'
            f'<path d="M{-w * .3:.0f} {-h:.0f}H{w * .3:.0f}l{-w * .02:.0f} {h * .14:.0f}H{-w * .28:.0f}z" fill="{C["white"]}" opacity=".9"/>'
            + ''.join(f'<path d="M{x:.0f} {-h * .7:.0f}v{h * .5:.0f}" stroke="{C["ink"]}" stroke-width="4" opacity=".18"/>' for x in (-w * .2, -w * .05, w * .1, w * .22)))


def aurora_band(w=600):
    return ''.join(f'<path d="M{-w / 2:.0f} {y}q{w * .25:.0f} -40 {w * .5:.0f} 0t{w * .5:.0f} 0" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" opacity="{o}"/>'
                   for y, c, sw, o in ((0, C["sky"], 16, .55), (22, C["vio2"], 12, .5), (40, C["pink"], 8, .45)))


def lake_island(w=280, h=60):  # 칼데라 호수 속 화산섬 (탈)
    return (f'<ellipse rx="{w / 2:.0f}" ry="{h / 2:.0f}" fill="{C["sky"]}"/>'
            f'<ellipse rx="{w / 2 - 10:.0f}" ry="{h / 2 - 7:.0f}" fill="none" stroke="{C["white"]}" stroke-width="3" opacity=".5"/>'
            f'<path d="M{-w * .16:.0f} {h * .08:.0f}Q{-w * .05:.0f} {-h * .7:.0f} 0 {-h * .72:.0f}Q{w * .05:.0f} {-h * .7:.0f} {w * .16:.0f} {h * .08:.0f}z" fill="{C["vio2"]}"/>'
            f'<ellipse cx="0" cy="{-h * .66:.0f}" rx="{w * .03:.0f}" ry="4" fill="{C["sky2"]}"/>')


def crater_lake_mtn(w=400, h=170, col=None):  # 꼭대기가 움푹 파여 호수가 있는 산 (천지·루아페후)
    col = col or C["lav"]
    out = (f'<path d="M{-w / 2:.0f} 0Q{-w * .3:.0f} {-h * .6:.0f} {-w * .16:.0f} {-h:.0f}L{-w * .08:.0f} {-h * .86:.0f}H{w * .08:.0f}L{w * .16:.0f} {-h:.0f}Q{w * .3:.0f} {-h * .6:.0f} {w / 2:.0f} 0z" fill="{col}"/>'
           f'<ellipse cx="0" cy="{-h * .88:.0f}" rx="{w * .1:.0f}" ry="{h * .05:.0f}" fill="{C["sky2"]}"/>'
           f'<path d="M{-w * .16:.0f} {-h:.0f}l{-w * .05:.0f} {h * .2:.0f}l{w * .04:.0f} {-h * .04:.0f}l{w * .03:.0f} {h * .06:.0f}z" fill="{C["white"]}" opacity=".9"/>'
           f'<path d="M{w * .16:.0f} {-h:.0f}l{w * .05:.0f} {h * .2:.0f}l{-w * .04:.0f} {-h * .04:.0f}l{-w * .03:.0f} {h * .06:.0f}z" fill="{C["white"]}" opacity=".9"/>')
    return out


def steam(h=110):
    return ''.join(f'<path d="M{x} 0q-14 -{h * .25:.0f} 0 -{h * .5:.0f}t0 -{h * .5:.0f}" fill="none" stroke="{C["white"]}" stroke-width="9" stroke-linecap="round" opacity=".8"/>' for x in (-26, 0, 26))


def chimney(h=120, col=None):  # 요정 굴뚝: 기둥 + 모자 바위
    col = col or C["pale2"]
    return (f'<path d="M{-h * .16:.0f} 0Q{-h * .12:.0f} {-h * .6:.0f} {-h * .07:.0f} {-h * .86:.0f}H{h * .07:.0f}Q{h * .12:.0f} {-h * .6:.0f} {h * .16:.0f} 0z" fill="{col}"/>'
            f'<path d="M{-h * .16:.0f} {-h * .84:.0f}Q0 {-h * 1.05:.0f} {h * .16:.0f} {-h * .84:.0f}z" fill="{C["ind2"]}"/>')


def balloon_hot(r=40, col=None):
    col = col or C["coral"]
    return (f'<path d="M0 {r * 1.25:.0f}C{-r * 1.3:.0f} {r * .2:.0f} {-r:.0f} {-r:.0f} 0 {-r:.0f}C{r:.0f} {-r:.0f} {r * 1.3:.0f} {r * .2:.0f} 0 {r * 1.25:.0f}z" fill="{col}"/>'
            f'<path d="M0 {-r:.0f}C{-r * .4:.0f} {-r * .4:.0f} {-r * .35:.0f} {r * .5:.0f} 0 {r * 1.25:.0f}C{r * .35:.0f} {r * .5:.0f} {r * .4:.0f} {-r * .4:.0f} 0 {-r:.0f}" fill="{C["gold"]}"/>'
            f'<rect x="{-r * .18:.0f}" y="{r * 1.4:.0f}" width="{r * .36:.0f}" height="{r * .28:.0f}" rx="3" fill="{C["ink2"]}"/>')


def rising_sun(r=60):
    return f'<circle r="{r}" fill="{C["coral2"]}"/><circle r="{r * .72:.0f}" fill="{C["coral"]}" opacity=".6"/>'


def cloud_band(w=220):
    return (f'<path d="M{-w / 2:.0f} 0q{w * .1:.0f} -26 {w * .22:.0f} -10q{w * .1:.0f} -30 {w * .26:.0f} -6q{w * .14:.0f} -22 {w * .26:.0f} 4q{w * .14:.0f} -6 {w * .26:.0f} 12z" fill="{C["white"]}" opacity=".95"/>')


def globe_cones(r=120):
    out = globe(r)
    for a, d, s in ((-40, .55, 1), (10, .35, .8), (60, .6, .9), (150, .5, .7), (200, .3, .85), (250, .58, .75)):
        x, y = math.cos(math.radians(a)) * r * d, math.sin(math.radians(a)) * r * d
        out += place(f'<path d="M-10 0L0 -26L10 0z" fill="{C["coral2"]}"/><path d="M-3 -18L0 -26L3 -18z" fill="{C["gold"]}"/>', round(x), round(y + 10), s)
    out += f'<ellipse rx="{r * 1.28:.0f}" ry="{r * .3:.0f}" fill="none" stroke="{C["vio2"]}" stroke-width="5" opacity=".55" transform="rotate(-14)"/>'
    return out


def lakes5(w=260):
    return ''.join(f'<ellipse cx="{-w / 2 + i * w / 4.4:.0f}" cy="{(i % 2) * 10}" rx="{w * .1:.0f}" ry="{w * .035:.0f}" fill="{C["sky"]}" opacity=".9"/>' for i in range(5))


S_ = []


def add(url, key, parts, **kw):
    S_.append((url, key, u(key, parts, **kw)))


add('/us/volcano-map.html', 'us-volcano-map', [
    p(cone(320, 230, C["lav"], snow=True), 560, G), shadow(560, G, 150),
    p(shield_v(420, 110, C["ind2"]), 300, G + 4), p(waves(300, 0), 230, G + 18), sparkle(700, 110, 12, C["gold3"])], bg=5, zoom=1.18)
add('/ca/volcano-map.html', 'ca-volcano-map', [
    p(aurora_band(640), 400, 90), p(cone(300, 220, C["lav"], snow=True), 300, G), p(tuya(240, 110, C["vio2"]), 590, G), shadow(440, G, 230)], bg=7, zoom=1.18)
add('/ph/volcano-map.html', 'ph-volcano-map', [
    p(cone(330, 220, C["lav"], snow=False, plume=True), 300, G), shadow(300, G, 150),
    p(lake_island(250, 64), 590, 360), p(palm(190), 710, G)], bg=3, zoom=1.18)
add('/nz/volcano-map.html', 'nz-volcano-map', [
    p(crater_lake_mtn(380, 200, C["lav"]), 330, G), shadow(330, G, 170), p(steam(120), 610, 330),
    f'<ellipse cx="610" cy="345" rx="70" ry="16" fill="{C["sky"]}" opacity=".8"/>', p(koru(60), 680, 170)], bg=1, zoom=1.18)
add('/in/volcano-map.html', 'in-volcano-map', [
    f'<rect x="0" y="330" width="800" height="120" fill="{C["sky"]}" opacity=".35"/>',
    p(cone(300, 190, C["vio2"], snow=False, plume=True, glow=True), 360, 350), p(waves(700, 0), 400, 362), p(waves(700, 0, C["sky2"]), 430, 392),
    p(banca(160), 640, 380)], bg=3, ground=False, zoom=1.15)
add('/en/volcano-map.html', 'en-volcano-map', [
    p(globe_cones(140), 400, 225), sparkle(150, 110, 14, C["gold3"]), sparkle(660, 330, 12, C["white"]), sparkle(640, 90, 10, C["lav"])], bg=0, ground=False, zoom=1.2)
add('/jp/kazan-map.html', 'jp-volcano-map', [
    p(rising_sun(62), 600, 130), p(cone(420, 250, C["ind2"], snow=True), 380, G), shadow(380, G, 190),
    p(cloud_band(240), 230, 300), p(cloud_band(200), 600, 330)], bg=6, zoom=1.15)
add('/zh/huoshan-ditu.html', 'zh-volcano-map', [
    p(crater_lake_mtn(440, 210, C["vio2"]), 360, G - 20), p(lakes5(300), 420, G + 6), shadow(360, G - 20, 180), sparkle(660, 120, 12, C["gold3"])], bg=4, zoom=1.15)
add('/tr/volkan-haritasi.html', 'tr-volcano-map', [
    p(cone(360, 240, C["lav"], snow=True), 300, G), p(cone(200, 140, C["lav2"], snow=True), 470, G), shadow(360, G, 200),
    p(chimney(120), 600, G), p(chimney(90), 660, G), p(chimney(70), 545, G), p(balloon_hot(34), 640, 140), p(balloon_hot(22, C["vio2"]), 520, 110)], bg=2, zoom=1.15)

SCENES = S_
