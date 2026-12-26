"""VN: Đổi ngày âm dương + lịch âm hôm nay (new page, 2026-12-18). Writes overlay/vn/doi-ngay-am-duong.html.
Template: /vn/tinh-so-ngay-giua-hai-ngay.html.
Checked 18/12/2026: QĐ 121-CP (8/8/1967, múi giờ 7, kinh tuyến 105°E, hiệu lực 1/1/1968), QĐ 134/2002/QĐ-TTg;
Tết 2025/2026/2027 lunar spans from official holiday notices (asserted below); Giỗ Tổ 2026 = 26/4.
Verified: JS == Python for every day 1900-2100; round trip OK; with tz=8 month starts match 6tail lunar-javascript 1929-2100
except 2057-09 (new moon at midnight).

Vietnamese / Chinese lunisolar calendar from astronomy.
New moon: Meeus, Astronomical Algorithms 2nd ed., ch.49 (full periodic + planetary terms).
Sun: Meeus ch.25 (apparent longitude, low accuracy). Delta T: Espenak & Meeus polynomials (NASA).
Rules (as in Ho Ngoc Duc's published description and Quyet dinh 121-CP): day starts at local midnight of
time zone tz; month 11 contains the winter solstice; in a 13-month year the first month without a
principal term (sun longitude multiple of 30 deg) is the leap month."""
import math
from functools import lru_cache

R = math.pi / 180


def jdn(d, m, y):
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045


def from_jdn(j):
    a = j + 32044
    b = (4 * a + 3) // 146097
    c = a - 146097 * b // 4
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    return e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), 100 * b + d - 4800 + m // 10


def delta_t(y):  # seconds
    if y < 1920:
        t = y - 1900; return -2.79 + 1.494119 * t - 0.0598939 * t ** 2 + 0.0061966 * t ** 3 - 0.000197 * t ** 4
    if y < 1941:
        t = y - 1920; return 21.20 + 0.84493 * t - 0.076100 * t ** 2 + 0.0020936 * t ** 3
    if y < 1961:
        t = y - 1950; return 29.07 + 0.407 * t - t ** 2 / 233 + t ** 3 / 2547
    if y < 1986:
        t = y - 1975; return 45.45 + 1.067 * t - t ** 2 / 260 - t ** 3 / 718
    if y < 2005:
        t = y - 2000; return 63.86 + 0.3345 * t - 0.060374 * t ** 2 + 0.0017275 * t ** 3 + 0.000651814 * t ** 4 + 0.00002373599 * t ** 5
    if y < 2050:
        t = y - 2000; return 62.92 + 0.32217 * t + 0.005589 * t ** 2
    return -20 + 32 * ((y - 1820) / 100) ** 2 - 0.5628 * (2150 - y)


def dt_days(jd):
    return delta_t(2000 + (jd - 2451545) / 365.25) / 86400


NM = [(-0.40720, 0, 0, 1, 0), (0.17241, 1, 1, 0, 0), (0.01608, 0, 0, 2, 0), (0.01039, 0, 0, 0, 2), (0.00739, 1, -1, 1, 0),
      (-0.00514, 1, 1, 1, 0), (0.00208, 2, 2, 0, 0), (-0.00111, 0, 0, 1, -2), (-0.00057, 0, 0, 1, 2), (0.00056, 1, 1, 2, 0),
      (-0.00042, 0, 0, 3, 0), (0.00042, 1, 1, 0, 2), (0.00038, 1, 1, 0, -2), (-0.00024, 1, -1, 2, 0), (-0.00007, 0, 2, 1, 0),
      (0.00004, 0, 0, 2, -2), (0.00004, 0, 3, 0, 0), (0.00003, 0, 1, 1, -2), (0.00003, 0, 0, 2, 2), (-0.00003, 0, 1, 1, 2),
      (0.00003, 0, -1, 1, 2), (-0.00002, 0, -1, 1, -2), (-0.00002, 0, 1, 3, 0), (0.00002, 0, 0, 4, 0)]
PL = [(299.77, 0.107408, 0.000325), (251.88, 0.016321, 0.000165), (251.83, 26.651886, 0.000164), (349.42, 36.412478, 0.000126),
      (84.66, 18.206239, 0.000110), (141.74, 53.303771, 0.000062), (207.14, 2.453732, 0.000060), (154.84, 7.306860, 0.000056),
      (34.52, 27.261239, 0.000047), (207.19, 0.121824, 0.000042), (291.34, 1.844379, 0.000040), (161.72, 24.198154, 0.000037),
      (239.56, 25.513099, 0.000035), (331.55, 3.592518, 0.000023)]


def new_moon_ut(k):
    T = k / 1236.85
    jde = 2451550.09766 + 29.530588861 * k + 0.00015437 * T * T - 0.000000150 * T ** 3 + 0.00000000073 * T ** 4
    E = 1 - 0.002516 * T - 0.0000074 * T * T
    M = (2.5534 + 29.10535670 * k - 0.0000014 * T * T - 0.00000011 * T ** 3) * R
    Mp = (201.5643 + 385.81693528 * k + 0.0107582 * T * T + 0.00001238 * T ** 3 - 0.000000058 * T ** 4) * R
    F = (160.7108 + 390.67050284 * k - 0.0016118 * T * T - 0.00000227 * T ** 3 + 0.000000011 * T ** 4) * R
    Om = (124.7746 - 1.56375588 * k + 0.0020672 * T * T + 0.00000215 * T ** 3) * R
    c = -0.00017 * math.sin(Om)
    for a, e, m, mp, f in NM:
        c += a * (E ** e) * math.sin(m * M + mp * Mp + f * F)
    A1 = (299.77 + 0.107408 * k - 0.009173 * T * T)
    c += 0.000325 * math.sin(A1 * R)
    for a0, a1, co in PL[1:]:
        c += co * math.sin((a0 + a1 * k) * R)
    jde += c
    return jde - dt_days(jde)


def sun_long(jd_ut):
    jde = jd_ut + dt_days(jd_ut)
    T = (jde - 2451545) / 36525
    L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T
    M = (357.52911 + 35999.05029 * T - 0.0001537 * T * T) * R
    C = (1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M) + 0.000289 * math.sin(3 * M)
    Om = (125.04 - 1934.136 * T) * R
    return (L0 + C - 0.00569 - 0.00478 * math.sin(Om)) % 360


def nm_day(k, tz):
    return math.floor(new_moon_ut(k) + 0.5 + tz / 24)


def sector(day, tz):  # principal-term sector at local midnight that starts day
    return int(sun_long(day - 0.5 - tz / 24) // 30)


def k_near(day):
    return round((day - 2451550.1) / 29.530588861)


def month_start_k(day, tz):  # k of the lunar month containing local day
    k = k_near(day)
    while nm_day(k, tz) > day:
        k -= 1
    while nm_day(k + 1, tz) <= day:
        k += 1
    return k


def solstice_day(y, tz):  # local day on which sun reaches 270 deg in December of y
    d = jdn(19, 12, y)
    while True:
        if int(sun_long(d + 0.5 - tz / 24) // 30) == 9:  # at end of day d past 270
            return d
        d += 1


@lru_cache(maxsize=None)
def year_months(y, tz):
    """Months from month 11 of year y (contains Dec solstice of y) to just before month 11 of y+1.
    Returns list of (start_day, month_number, leap, lunar_year)."""
    ka = month_start_k(solstice_day(y, tz), tz)
    kb = month_start_k(solstice_day(y + 1, tz), tz)
    n = kb - ka
    leap_i = -1
    if n == 13:
        for i in range(1, 13):
            if sector(nm_day(ka + i, tz), tz) == sector(nm_day(ka + i + 1, tz), tz):
                leap_i = i
                break
    out = []
    num = 11
    for i in range(n):
        if i == leap_i:
            out.append((nm_day(ka + i, tz), out[-1][1], True))
            continue
        if i > 0:
            num = num % 12 + 1
        out.append((nm_day(ka + i, tz), num, False))
    return [(s, m, l, y if (m >= 11 and i < 3) else y + 1) for i, (s, m, l) in enumerate(out)] + [(nm_day(kb, tz), None, None, None)]


def solar2lunar(d, m, y, tz=7):
    day = jdn(d, m, y)
    for yy in (y, y - 1):
        ms = year_months(yy, tz)
        if ms[0][0] <= day:
            for i in range(len(ms) - 1):
                if ms[i][0] <= day < ms[i + 1][0]:
                    s, mm, lp, ly = ms[i]
                    return day - s + 1, mm, ly, lp, ms[i + 1][0] - s
    raise ValueError


def lunar2solar(ld, lm, ly, leap=False, tz=7):
    ms = year_months(ly if lm >= 11 else ly - 1, tz)
    for i in range(len(ms) - 1):
        s, mm, lp, yy = ms[i]
        if mm == lm and lp == leap and yy == ly:
            ln = ms[i + 1][0] - s
            if ld > ln:
                return None
            return from_jdn(s + ld - 1)
    return None


CAN = ['Giáp', 'Ất', 'Bính', 'Đinh', 'Mậu', 'Kỷ', 'Canh', 'Tân', 'Nhâm', 'Quý']
CHI = ['Tý', 'Sửu', 'Dần', 'Mão', 'Thìn', 'Tỵ', 'Ngọ', 'Mùi', 'Thân', 'Dậu', 'Tuất', 'Hợi']


def cc_year(y):
    return CAN[(y + 6) % 10] + ' ' + CHI[(y + 8) % 12]


def cc_month(m, y):
    return CAN[(y * 12 + m + 3) % 10] + ' ' + CHI[(m + 1) % 12]


def cc_day(d, m, y):
    j = jdn(d, m, y)
    return CAN[(j + 9) % 10] + ' ' + CHI[(j + 1) % 12]


TK = ['Xuân phân', 'Thanh minh', 'Cốc vũ', 'Lập hạ', 'Tiểu mãn', 'Mang chủng', 'Hạ chí', 'Tiểu thử', 'Đại thử', 'Lập thu', 'Xử thử', 'Bạch lộ',
      'Thu phân', 'Hàn lộ', 'Sương giáng', 'Lập đông', 'Tiểu tuyết', 'Đại tuyết', 'Đông chí', 'Tiểu hàn', 'Đại hàn', 'Lập xuân', 'Vũ thủy', 'Kinh trập']


def tiet_khi(d, m, y, tz=7):
    day = jdn(d, m, y)
    return TK[int(sun_long(day + 0.5 - tz / 24) // 15)]




# ---------------------------------------------------------------- page
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/vn/doi-ngay-am-duong.html'
URL = 'https://honglifecalc.com' + PATH
TEMPLATE = 'vn/tinh-so-ngay-giua-hai-ngay.html'
CHK = '18/12/2026'
TITLE = 'Đổi ngày âm dương online – Lịch âm hôm nay, lịch vạn niên 2027'
H1 = 'Đổi ngày âm dương – Lịch âm hôm nay'
DESC = ('Đổi ngày dương sang âm, âm qua dương có tháng nhuận, theo giờ Hà Nội (UTC+7). '
        'Lịch âm hôm nay, can chi, tiết khí. Tết Đinh Mùi 2027: thứ Bảy 6/2/2027.')
W = ['Chủ nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy']
GIAP = ['Chuột', 'Trâu', 'Hổ', 'Mèo', 'Rồng', 'Rắn', 'Ngựa', 'Dê', 'Khỉ', 'Gà', 'Chó', 'Lợn']


def wd(d, m, y):
    return W[(jdn(d, m, y) + 1) % 7]


def ds(t):
    return f'{t[0]}/{t[1]}/{t[2]}'


def mung(d):
    return f'mùng {d}' if d <= 10 else (f'{d} (rằm)' if d == 15 else str(d))


MN = {1: 'Giêng', 11: 'Một', 12: 'Chạp'}


def mname(m, leap=False):
    return ('nhuận ' if leap else '') + MN.get(m, str(m))


# ---- numbers used in the article (all computed with the algorithm above)
TET = [(y, cc_year(y), GIAP[(y + 8) % 12], lunar2solar(1, 1, y)) for y in range(2020, 2036)]
assert lunar2solar(1, 1, 2025) == (29, 1, 2025) and lunar2solar(1, 1, 2026) == (17, 2, 2026) and lunar2solar(1, 1, 2027) == (6, 2, 2027)
# official holiday spans (checked 18/12/2026): 2025: 25/1 = 26 Chạp, 2/2 = mùng 5; 2026: 14/2 = 27 Chạp, 22/2 = mùng 6;
# 2027: 4/2 = 28 Chạp, 10/2 = mùng 5
assert solar2lunar(25, 1, 2025)[:2] == (26, 12) and solar2lunar(2, 2, 2025)[:2] == (5, 1)
assert solar2lunar(14, 2, 2026)[:2] == (27, 12) and solar2lunar(22, 2, 2026)[:2] == (6, 1)
assert solar2lunar(4, 2, 2027)[:2] == (28, 12) and solar2lunar(10, 2, 2027)[:2] == (5, 1)
assert lunar2solar(10, 3, 2026) == (26, 4, 2026)  # Giỗ Tổ 2026 = 26/4 (hatinh.gov.vn)
assert lunar2solar(1, 1, 1985) == (21, 1, 1985) and lunar2solar(1, 1, 1985, tz=8) == (20, 2, 1985)
assert lunar2solar(1, 1, 2007) == (17, 2, 2007) and lunar2solar(1, 1, 2030) == (2, 2, 2030) and lunar2solar(1, 1, 2053) == (18, 2, 2053)

LE27 = [('Tết Nguyên đán (mùng 1 tháng Giêng)', 1, 1), ('Rằm tháng Giêng (Tết Nguyên tiêu)', 15, 1), ('Giỗ Tổ Hùng Vương', 10, 3),
        ('Lễ Phật đản', 15, 4), ('Tết Đoan ngọ', 5, 5), ('Rằm tháng Bảy (Vu Lan)', 15, 7), ('Tết Trung thu', 15, 8)]
LE_ROWS = [[n, f'{d}/{m}', ds(lunar2solar(d, m, 2027)), wd(*lunar2solar(d, m, 2027))] for n, d, m in LE27]
LE_ROWS.insert(0, ['Ông Công ông Táo (23 tháng Chạp Bính Ngọ)', '23/12', ds(lunar2solar(23, 12, 2026)), wd(*lunar2solar(23, 12, 2026))])
LE_ROWS.insert(1, ['Tất niên (29 tháng Chạp Bính Ngọ – tháng thiếu)', '29/12', ds(lunar2solar(29, 12, 2026)), wd(*lunar2solar(29, 12, 2026))])
assert lunar2solar(30, 12, 2026) is None  # Chạp Bính Ngọ chỉ có 29 ngày

# tiết khí 2027
TK27 = []
prev = None
for j in range(jdn(1, 1, 2027), jdn(1, 1, 2028)):
    d, m, y = from_jdn(j)
    t = tiet_khi(d, m, y)
    if t != prev and j != jdn(1, 1, 2027):
        TK27.append((t, f'{d}/{m}/2027'))
    prev = t
assert len(TK27) == 24

# example 1: today in the article = a fixed sample date (not "today")
E1 = solar2lunar(18, 12, 2026)
assert E1[:4] == (10, 11, 2026, False)
# example 2: birthday
B = solar2lunar(20, 3, 1990)
B27 = lunar2solar(B[0], B[1], 2027)
B28 = lunar2solar(B[0], B[1], 2028)
# example 3: leap month 2025
N1, N2, N3 = lunar2solar(15, 6, 2025), lunar2solar(15, 6, 2025, True), lunar2solar(1, 7, 2025)
# example 4: leap 5 in 2028
N28a, N28b = lunar2solar(1, 5, 2028, True), lunar2solar(1, 6, 2028)
TC27 = lunar2solar(15, 8, 2027)

CSS = '''<style id="ad-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}#out{overflow:hidden}
.ad-tabs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:6px;margin:0 0 12px}
.ad-tabs button{font:inherit;font-size:14px;font-weight:700;padding:10px 6px;border-radius:10px;border:1px solid var(--line);background:var(--paper);color:var(--ink);cursor:pointer;min-height:44px}
.ad-tabs button[aria-selected=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.ad-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr);gap:8px}
.ad-today{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:0 0 12px;font-size:14px;line-height:1.55}
.ad-today h3{margin:0 0 4px;font-size:15px}
.ad-cal{margin-top:14px}.ad-cal-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}
.ad-cal-h b{font-size:15px}.ad-cal-h button{font:inherit;border:1px solid var(--line);background:var(--paper);border-radius:8px;min-width:40px;min-height:36px;cursor:pointer;color:var(--ink)}
.ad-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:3px}
.ad-grid .w{font-size:11.5px;font-weight:700;color:var(--muted);text-align:center;padding:2px 0}
.ad-grid button{font:inherit;border:1px solid var(--line);background:var(--paper);border-radius:8px;padding:5px 2px;text-align:center;cursor:pointer;min-width:0;color:var(--ink)}
.ad-grid button b{display:block;font-size:15px}.ad-grid button small{display:block;font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ad-grid button.m1 small{color:var(--bad);font-weight:700}.ad-grid button.td{border-color:var(--gold);box-shadow:inset 0 0 0 1px var(--gold)}
.ad-grid button.sel{background:var(--navy);color:#fff}.ad-grid button.sel small{color:#FFD45C}
.ad-note{font-size:12.5px;color:var(--muted);margin-top:10px}
.f small{display:block;color:var(--muted);font-size:12.5px;margin-top:4px}
.chk{display:flex;gap:8px;align-items:center;font-size:14px;margin:6px 0 2px}.chk input{width:auto}
#out .kv div:nth-child(even){font-family:inherit;font-weight:700}
</style>'''

DOPT = ''.join(f'<option value="{i}">{"Mùng " + str(i) if i <= 10 else i}</option>' for i in range(1, 31))
MOPT = ''.join(f'<option value="{i}">Tháng {mname(i)}{" (1)" if i == 1 else ""}</option>' for i in range(1, 13))
FORM = f'''<form class="card" id="form" onsubmit="return false"><h2>Chọn kiểu đổi ngày</h2>
<div class="ad-tabs" role="tablist"><button type="button" role="tab" id="tab1" aria-selected="true">Dương → Âm</button><button type="button" role="tab" id="tab2" aria-selected="false">Âm → Dương</button></div>
<div id="p1"><label class="f"><span>Ngày dương lịch</span><input id="sd" type="date" min="1901-01-01" max="2099-12-31"><small>Mặc định là hôm nay theo giờ Việt Nam.</small></label></div>
<div id="p2" hidden><div class="ad-row"><label class="f"><span>Ngày âm</span><select id="ld">{DOPT}</select></label>
<label class="f"><span>Tháng âm</span><select id="lm">{MOPT}</select></label>
<label class="f"><span>Năm âm</span><input id="ly" type="number" inputmode="numeric" min="1901" max="2099" value="2027"></label></div>
<label class="chk"><input id="leap" type="checkbox" disabled> <span id="leapl">Tháng nhuận</span></label><small id="leaph" style="display:block;color:var(--muted);font-size:12.5px"></small></div>
</form><section class="card" id="out" aria-live="polite"><p>Đang tính lịch âm hôm nay…</p></section>'''

CORE = r'''const AL=(function(){
const R=Math.PI/180,TZ=7,fl=Math.floor;
const jdn=(d,m,y)=>{const a=fl((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+fl((153*mm+2)/5)+365*yy+fl(yy/4)-fl(yy/100)+fl(yy/400)-32045};
const fromJdn=j=>{const a=j+32044,b=fl((4*a+3)/146097),c=a-fl(146097*b/4),d=fl((4*c+3)/1461),e=c-fl(1461*d/4),m=fl((5*e+2)/153);return[e-fl((153*m+2)/5)+1,m+3-12*fl(m/10),100*b+d-4800+fl(m/10)]};
function dT(jd){const y=2000+(jd-2451545)/365.25;let t,s;
 if(y<1920){t=y-1900;s=-2.79+1.494119*t-0.0598939*t*t+0.0061966*t**3-0.000197*t**4}
 else if(y<1941){t=y-1920;s=21.20+0.84493*t-0.0761*t*t+0.0020936*t**3}
 else if(y<1961){t=y-1950;s=29.07+0.407*t-t*t/233+t**3/2547}
 else if(y<1986){t=y-1975;s=45.45+1.067*t-t*t/260-t**3/718}
 else if(y<2005){t=y-2000;s=63.86+0.3345*t-0.060374*t*t+0.0017275*t**3+0.000651814*t**4+0.00002373599*t**5}
 else if(y<2050){t=y-2000;s=62.92+0.32217*t+0.005589*t*t}
 else s=-20+32*((y-1820)/100)**2-0.5628*(2150-y);return s/86400}
// new moon: Meeus, Astronomical Algorithms ch.49
const NM=[[-0.40720,0,0,1,0],[0.17241,1,1,0,0],[0.01608,0,0,2,0],[0.01039,0,0,0,2],[0.00739,1,-1,1,0],[-0.00514,1,1,1,0],[0.00208,2,2,0,0],[-0.00111,0,0,1,-2],[-0.00057,0,0,1,2],[0.00056,1,1,2,0],[-0.00042,0,0,3,0],[0.00042,1,1,0,2],[0.00038,1,1,0,-2],[-0.00024,1,-1,2,0],[-0.00007,0,2,1,0],[0.00004,0,0,2,-2],[0.00004,0,3,0,0],[0.00003,0,1,1,-2],[0.00003,0,0,2,2],[-0.00003,0,1,1,2],[0.00003,0,-1,1,2],[-0.00002,0,-1,1,-2],[-0.00002,0,1,3,0],[0.00002,0,0,4,0]];
const PL=[[251.88,0.016321,0.000165],[251.83,26.651886,0.000164],[349.42,36.412478,0.000126],[84.66,18.206239,0.000110],[141.74,53.303771,0.000062],[207.14,2.453732,0.000060],[154.84,7.306860,0.000056],[34.52,27.261239,0.000047],[207.19,0.121824,0.000042],[291.34,1.844379,0.000040],[161.72,24.198154,0.000037],[239.56,25.513099,0.000035],[331.55,3.592518,0.000023]];
function newMoon(k){const T=k/1236.85;let jde=2451550.09766+29.530588861*k+0.00015437*T*T-0.00000015*T**3+0.00000000073*T**4;
 const E=1-0.002516*T-0.0000074*T*T,M=(2.5534+29.1053567*k-0.0000014*T*T-0.00000011*T**3)*R,Mp=(201.5643+385.81693528*k+0.0107582*T*T+0.00001238*T**3-0.000000058*T**4)*R,
 F=(160.7108+390.67050284*k-0.0016118*T*T-0.00000227*T**3+0.000000011*T**4)*R,Om=(124.7746-1.56375588*k+0.0020672*T*T+0.00000215*T**3)*R;
 let c=-0.00017*Math.sin(Om);for(const[a,e,m,mp,f]of NM)c+=a*E**e*Math.sin(m*M+mp*Mp+f*F);
 c+=0.000325*Math.sin((299.77+0.107408*k-0.009173*T*T)*R);for(const[a0,a1,co]of PL)c+=co*Math.sin((a0+a1*k)*R);jde+=c;return jde-dT(jde)}
// apparent solar longitude: Meeus ch.25
function sunLong(ut){const jde=ut+dT(ut),T=(jde-2451545)/36525,L0=280.46646+36000.76983*T+0.0003032*T*T,M=(357.52911+35999.05029*T-0.0001537*T*T)*R;
 const C=(1.914602-0.004817*T-0.000014*T*T)*Math.sin(M)+(0.019993-0.000101*T)*Math.sin(2*M)+0.000289*Math.sin(3*M),Om=(125.04-1934.136*T)*R;
 return(((L0+C-0.00569-0.00478*Math.sin(Om))%360)+360)%360}
const nmDay=k=>fl(newMoon(k)+0.5+TZ/24);
const sector=d=>fl(sunLong(d-0.5-TZ/24)/30);
function monthK(day){let k=Math.round((day-2451550.1)/29.530588861);while(nmDay(k)>day)k--;while(nmDay(k+1)<=day)k++;return k}
function solstice(y){let d=jdn(19,12,y);while(fl(sunLong(d+0.5-TZ/24)/30)!==9)d++;return d}
const cache={};
function yearMonths(y){if(cache[y])return cache[y];const ka=monthK(solstice(y)),kb=monthK(solstice(y+1)),n=kb-ka;let li=-1;
 if(n===13)for(let i=1;i<13;i++)if(sector(nmDay(ka+i))===sector(nmDay(ka+i+1))){li=i;break}
 const out=[];let num=11;for(let i=0;i<n;i++){if(i===li){out.push([nmDay(ka+i),out[i-1][1],true]);continue}if(i>0)num=num%12+1;out.push([nmDay(ka+i),num,false])}
 const r=out.map((x,i)=>x.concat([x[1]>=11&&i<3?y:y+1]));r.push([nmDay(kb)]);return cache[y]=r}
function s2l(d,m,y){const day=jdn(d,m,y);for(const yy of[y,y-1]){const ms=yearMonths(yy);if(ms[0][0]<=day)for(let i=0;i<ms.length-1;i++)if(ms[i][0]<=day&&day<ms[i+1][0])return{d:day-ms[i][0]+1,m:ms[i][1],y:ms[i][3],leap:ms[i][2],len:ms[i+1][0]-ms[i][0],jd:day}}return null}
function l2s(ld,lm,ly,leap){const ms=yearMonths(lm>=11?ly:ly-1);for(let i=0;i<ms.length-1;i++){const[s,mm,lp,yy]=ms[i];if(mm===lm&&lp===!!leap&&yy===ly){const len=ms[i+1][0]-s;if(ld>len)return{err:len};return{date:fromJdn(s+ld-1),len}}}return null}
function leapOf(ly){const ms=yearMonths(ly-1).concat(yearMonths(ly));for(const x of ms)if(x[2]&&x[3]===ly)return x[1];return 0}
const CAN=['Giáp','Ất','Bính','Đinh','Mậu','Kỷ','Canh','Tân','Nhâm','Quý'],CHI=['Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi','Thân','Dậu','Tuất','Hợi'];
const ccY=y=>CAN[(y+6)%10]+' '+CHI[(y+8)%12],ccM=(m,y)=>CAN[(y*12+m+3)%10]+' '+CHI[(m+1)%12],ccD=j=>CAN[(j+9)%10]+' '+CHI[(j+1)%12];
const TK=['Xuân phân','Thanh minh','Cốc vũ','Lập hạ','Tiểu mãn','Mang chủng','Hạ chí','Tiểu thử','Đại thử','Lập thu','Xử thử','Bạch lộ','Thu phân','Hàn lộ','Sương giáng','Lập đông','Tiểu tuyết','Đại tuyết','Đông chí','Tiểu hàn','Đại hàn','Lập xuân','Vũ thủy','Kinh trập'];
const tk=j=>TK[fl(sunLong(j+0.5-TZ/24)/15)];
function tkStart(j){const t=tk(j);let s=j;while(tk(s-1)===t)s--;return s}
const TRUC=['Kiến','Trừ','Mãn','Bình','Định','Chấp','Phá','Nguy','Thành','Thu','Khai','Bế'];
function truc(j){const L=sunLong(j+0.5-TZ/24),mc=(fl((((L-315)%360)+360)%360/30)+2)%12;return TRUC[((((j+1)%12)-mc)%12+12)%12]}
return{jdn,fromJdn,s2l,l2s,leapOf,ccY,ccM,ccD,tk,tkStart,truc,CHI}})();
if(typeof module!=='undefined')module.exports=AL;
'''

JS = '<script>\n' + CORE + r'''
(function(){'use strict';
const $=id=>document.getElementById(id);
const WD=['Chủ nhật','Thứ Hai','Thứ Ba','Thứ Tư','Thứ Năm','Thứ Sáu','Thứ Bảy'],GIAP=['Chuột','Trâu','Hổ','Mèo','Rồng','Rắn','Ngựa','Dê','Khỉ','Gà','Chó','Lợn'];
const MN=m=>m===1?'Giêng':m===11?'Một':m===12?'Chạp':String(m);
const mung=d=>d<=10?'mùng '+d:d===15?'15 (rằm)':String(d);
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div>'+r[0]+'</div><div>'+r[1]+'</div>').join('')+'</div>';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
const fmt=a=>a[0]+'/'+a[1]+'/'+a[2];
function vnToday(){const n=new Date(Date.now()+7*3600e3);return[n.getUTCDate(),n.getUTCMonth()+1,n.getUTCFullYear()]}
function info(d,m,y){const l=AL.s2l(d,m,y),j=l.jd,s=AL.tkStart(j),tk=AL.tk(j);
 return{l,j,w:WD[(j+1)%7],cd:AL.ccD(j),cm:AL.ccM(l.m,l.y)+(l.leap?' (nhuận)':''),cy:AL.ccY(l.y),con:GIAP[(l.y+8)%12],conD:GIAP[(j+1)%12],tk,tks:fmt(AL.fromJdn(s)),truc:AL.truc(j)}}
const lunarTxt=l=>'ngày '+mung(l.d)+' tháng '+MN(l.m)+(l.leap?' nhuận':'')+' năm '+AL.ccY(l.y);
function detail(i){return kv([['Âm lịch',i.l.d+'/'+i.l.m+(i.l.leap?' nhuận':'')+'/'+i.l.y],['Ngày (can chi)',i.cd+' – ngày con '+i.conD],['Tháng',i.cm+' – tháng '+(i.l.len===30?'đủ (30 ngày)':'thiếu (29 ngày)')],
 ['Năm',i.cy+' – năm con '+i.con],['Tiết khí',i.tk+' (từ '+i.tks+')'],['Trực',i.truc]])}
let tab=1,calY,calM;
function todayBox(){const t=vnToday(),i=info(...t),nj=AL.fromJdn(i.j+1),n=info(...nj);
 return '<div class="ad-today"><h3>Lịch âm hôm nay</h3><b>'+i.w+', '+fmt(t)+'</b> dương lịch là <b>'+lunarTxt(i.l)+'</b> (ngày '+i.cd+', tiết '+i.tk+').<br>Ngày mai '+fmt(nj)+': '+lunarTxt(n.l)+', ngày '+n.cd+'.</div>'}
function cal(sel){const t=vnToday(),tj=AL.jdn(...t),first=AL.jdn(1,calM,calY),dim=new Date(Date.UTC(calY,calM,0)).getUTCDate(),off=(first+0)%7;
 let h='<div class="ad-cal"><div class="ad-cal-h"><button type="button" id="cp" aria-label="Tháng trước">‹</button><b>Tháng '+calM+'/'+calY+' – lịch âm dương</b><button type="button" id="cn" aria-label="Tháng sau">›</button></div><div class="ad-grid">';
 ['T2','T3','T4','T5','T6','T7','CN'].forEach(x=>h+='<div class="w">'+x+'</div>');
 for(let k=0;k<off;k++)h+='<div></div>';
 for(let d=1;d<=dim;d++){const l=AL.s2l(d,calM,calY),c=(l.d===1?'m1 ':'')+(l.jd===tj?'td ':'')+(l.jd===sel?'sel':'');
  h+='<button type="button" class="'+c+'" data-d="'+d+'" aria-label="'+d+'/'+calM+'/'+calY+' – âm '+l.d+'/'+l.m+(l.leap?' nhuận':'')+'"><b>'+d+'</b><small>'+(l.d===1?l.d+'/'+l.m+(l.leap?'N':''):l.d)+'</small></button>'}
 return h+'</div><p class="ad-note">Số nhỏ là ngày âm; ngày mùng 1 ghi kèm tháng (N = tháng nhuận). Viền vàng là hôm nay. Bấm vào một ngày để xem chi tiết.</p></div>'}
function leapUI(){const y=+$('ly').value,lm=+$('lm').value,lp=(y>=1901&&y<=2099)?AL.leapOf(y):0;$('leap').disabled=lp!==lm;if(lp!==lm)$('leap').checked=false;
 $('leaph').textContent=lp?'Năm '+y+' ('+AL.ccY(y)+') có tháng '+MN(lp)+' nhuận.':'Năm '+(y||'')+' không có tháng nhuận.'}
function draw(){let h=todayBox(),selJ;
 if(tab===1){const v=$('sd').value.split('-').map(Number);if(v.length<3||!v[0]||v[0]<1901||v[0]>2099){$('out').innerHTML=h+'<p>Chọn ngày trong khoảng 1901–2099.</p>';return}
  const[y,m,d]=v,i=info(d,m,y);selJ=i.j;calY=y;calM=m;
  h+=big('Ngày âm lịch của '+i.w+' '+d+'/'+m+'/'+y,i.l.d+'/'+i.l.m+(i.l.leap?' nhuận':''),lunarTxt(i.l))+detail(i)}
 else{leapUI();const ld=+$('ld').value,lm=+$('lm').value,ly=+$('ly').value,lp=$('leap').checked;
  if(!(ly>=1901&&ly<=2099)){$('out').innerHTML=h+'<p>Nhập năm âm lịch từ 1901 đến 2099.</p>';return}
  const r=AL.l2s(ld,lm,ly,lp);if(!r||r.err){$('out').innerHTML=h+big('Không có ngày này','—','Tháng '+MN(lm)+(lp?' nhuận':'')+' năm '+AL.ccY(ly)+' chỉ có '+(r?r.err:'?')+' ngày')+'';return}
  const[d,m,y]=r.date,i=info(d,m,y);selJ=i.j;calY=y;calM=m;
  h+=big('Ngày dương lịch của '+lunarTxt(i.l),['CN','T2','T3','T4','T5','T6','T7'][(i.j+1)%7]+' '+d+'/'+m+'/'+y,i.w+', ngày '+d+' tháng '+m+' năm '+y)+detail(i)}
 $('out').innerHTML=h+cal(selJ)+'<p class="ad-note">Tính theo giờ Hà Nội (UTC+7, kinh tuyến 105° Đông) như lịch chính thức của Việt Nam; tiết khí có thể lệch 1 ngày khi rơi sát nửa đêm.</p>';bindCal(selJ)}
function bindCal(sel){$('cp').onclick=()=>{calM--;if(calM<1){calM=12;calY--}redrawCal(sel)};$('cn').onclick=()=>{calM++;if(calM>12){calM=1;calY++}redrawCal(sel)};
 document.querySelectorAll('.ad-grid button').forEach(b=>b.onclick=()=>{setTab(1);$('sd').value=calY+'-'+String(calM).padStart(2,'0')+'-'+String(b.dataset.d).padStart(2,'0');draw()})}
function redrawCal(sel){if(calY<1901||calY>2099){calY=Math.min(2099,Math.max(1901,calY));}const c=document.querySelector('.ad-cal');c.outerHTML=cal(sel);bindCal(sel)}
function setTab(t){tab=t;$('tab1').setAttribute('aria-selected',t===1);$('tab2').setAttribute('aria-selected',t===2);$('p1').hidden=t!==1;$('p2').hidden=t!==2}
const t=vnToday();$('sd').value=t[2]+'-'+String(t[1]).padStart(2,'0')+'-'+String(t[0]).padStart(2,'0');
const tl=AL.s2l(...t);$('ld').value=tl.d;$('lm').value=tl.m;$('ly').value=tl.y;
$('tab1').onclick=()=>{setTab(1);draw()};$('tab2').onclick=()=>{setTab(2);draw()};
[['sd','input'],['ly','input'],['ld','change'],['lm','change'],['leap','change']].forEach(([id,ev])=>$(id).addEventListener(ev,draw));
draw();
})();
</script>'''

FAQ = [
    ('Lịch âm hôm nay là ngày bao nhiêu?',
     'Ô "Lịch âm hôm nay" ở đầu phần kết quả tự lấy ngày hiện tại theo giờ Việt Nam (UTC+7) và cho biết ngày mấy, tháng mấy âm lịch, ngày can chi, tiết khí, kèm luôn ngày mai. '
     f'Ví dụ thứ Sáu 18/12/2026 là ngày 10 tháng Một (tháng 11) năm Bính Ngọ, ngày Bính Dần.'),
    ('Tết Nguyên đán 2027 là ngày nào dương lịch?',
     'Mùng 1 Tết Đinh Mùi là thứ Bảy, 6/2/2027. Tháng Chạp năm Bính Ngọ chỉ có 29 ngày nên năm này không có ngày 30 Tết: tất niên rơi vào 29 tháng Chạp, tức thứ Sáu 5/2/2027. '
     'Cán bộ, công chức nghỉ Tết từ 4/2 đến hết 10/2/2027 (28 tháng Chạp đến mùng 5 tháng Giêng) theo văn bản 10065/VPCP-KGVX.'),
    ('Đổi ngày âm qua dương có tháng nhuận thì làm sao?',
     'Chọn tab "Âm → Dương", nhập ngày, tháng, năm âm. Nếu năm đó có tháng nhuận đúng tháng bạn chọn, ô "Tháng nhuận" sẽ bật lên để bạn tích. '
     f'Năm 2025 nhuận tháng 6: rằm tháng 6 thường là {ds(N1)}, còn rằm tháng 6 nhuận là {ds(N2)}.'),
    ('Năm 2026, 2027 có tháng nhuận không?',
     f'Không. Năm Bính Ngọ 2026 và Đinh Mùi 2027 đều có 12 tháng. Tháng nhuận gần nhất là tháng 6 năm Ất Tỵ 2025; lần tới là tháng 5 năm Mậu Thân 2028 (tháng 5 nhuận bắt đầu ngày {ds(N28a)}).'),
    ('Vì sao lịch âm Việt Nam có năm khác lịch Trung Quốc?',
     'Việt Nam tính âm lịch theo giờ UTC+7 (kinh tuyến 105° Đông), còn Trung Quốc theo UTC+8. Khi điểm sóc (trăng mới) hay trung khí rơi vào khoảng 23 giờ đến nửa đêm giờ Bắc Kinh, '
     'hai nước bắt đầu tháng khác ngày. Tết năm 1985 ở Việt Nam là 21/1, ở Trung Quốc là 20/2; Tết 2030 ở Việt Nam là 2/2, ở Trung Quốc là 3/2.'),
    ('Tháng đủ, tháng thiếu là gì?',
     'Tháng âm lịch dài 29 hoặc 30 ngày, tùy khoảng cách giữa hai lần trăng mới. Tháng 30 ngày gọi là tháng đủ, 29 ngày là tháng thiếu. Thứ tự đủ, thiếu không cố định, phải tính theo thiên văn cho từng năm.'),
    ('Hôm nay là ngày con gì?',
     'Mỗi ngày mang một địa chi trong 12 con giáp, lặp lại sau 12 ngày; can chi đầy đủ lặp lại sau 60 ngày. Phần kết quả ghi "ngày con …" ngay cạnh can chi của ngày. Ví dụ 18/12/2026 là ngày Bính Dần, tức ngày con Hổ.'),
    ('Lịch âm hôm nay là trực gì, tốt hay xấu?',
     'Công cụ có ghi trực (một trong 12 trực Kiến, Trừ, Mãn, Bình, Định, Chấp, Phá, Nguy, Thành, Thu, Khai, Bế) theo cách tính truyền thống. Việc xem ngày tốt, ngày xấu là phong tục, không phải quy định của lịch; trang này không chấm điểm tốt xấu.'),
    ('Năm 2027 là năm con gì?',
     'Năm âm lịch 2027 là năm Đinh Mùi, con Dê, bắt đầu từ 6/2/2027 và kết thúc ngày 25/1/2028. Người sinh từ 1/1 đến 5/2/2027 dương lịch vẫn thuộc năm Bính Ngọ (con Ngựa).'),
    ('Sinh nhật âm lịch năm nay rơi vào ngày nào?',
     f'Đổi ngày sinh dương sang âm một lần, rồi dùng tab "Âm → Dương" với năm cần xem. Ví dụ người sinh 20/3/1990 có ngày sinh âm là {B[0]}/{B[1]} năm Canh Ngọ; năm 2027 ngày này là {ds(B27)}, năm 2028 là {ds(B28)}.'),
]

T_TET = table(['Năm âm lịch', 'Can chi', 'Con giáp', 'Mùng 1 Tết (dương lịch)'],
              [[str(y), cc, g, f'{wd(*t)}, {ds(t)}'] for y, cc, g, t in TET])
T_LE = table(['Ngày lễ', 'Âm lịch', 'Dương lịch', 'Thứ'], LE_ROWS)
T_DIFF = table(['Năm', 'Tết ở Việt Nam (UTC+7)', 'Tết theo UTC+8 (Trung Quốc)', 'Chênh'], [
    ['1968 Mậu Thân', '29/1/1968', '30/1/1968', '1 ngày'], ['1969 Kỷ Dậu', '16/2/1969', '17/2/1969', '1 ngày'],
    ['1985 Ất Sửu', '21/1/1985', '20/2/1985', 'gần 1 tháng'], ['2007 Đinh Hợi', '17/2/2007', '18/2/2007', '1 ngày'],
    ['2030 Canh Tuất', '2/2/2030', '3/2/2030', '1 ngày'], ['2053 Quý Dậu', '18/2/2053', '19/2/2053', '1 ngày']])
assert cc_year(2053) == 'Quý Dậu' and cc_year(1969) == 'Kỷ Dậu' and lunar2solar(1, 1, 1969) == (16, 2, 1969)
T_TK = table(['Tiết khí', 'Bắt đầu (2027)', 'Tiết khí', 'Bắt đầu (2027)'],
             [[TK27[i][0], TK27[i][1], TK27[i + 12][0], TK27[i + 12][1]] for i in range(12)])
T_CAN = table(['Số cuối của năm', 'Thiên can', 'Ví dụ'], [
    ['0', 'Canh', '2030 Canh Tuất'], ['1', 'Tân', '2031 Tân Hợi'], ['2', 'Nhâm', '2032 Nhâm Tý'], ['3', 'Quý', '2033 Quý Sửu'],
    ['4', 'Giáp', '2024 Giáp Thìn'], ['5', 'Ất', '2025 Ất Tỵ'], ['6', 'Bính', '2026 Bính Ngọ'], ['7', 'Đinh', '2027 Đinh Mùi'],
    ['8', 'Mậu', '2028 Mậu Thân'], ['9', 'Kỷ', '2029 Kỷ Dậu']])
for y, cc in [(2030, 'Canh Tuất'), (2031, 'Tân Hợi'), (2032, 'Nhâm Tý'), (2033, 'Quý Sửu'), (2024, 'Giáp Thìn'), (2028, 'Mậu Thân'), (2029, 'Kỷ Dậu')]:
    assert cc_year(y) == cc

ANS = ('Đổi ngày âm dương ngay trên trang: chọn <b>Dương → Âm</b> hoặc <b>Âm → Dương</b> (có tháng nhuận), kết quả hiện cùng can chi, tiết khí và lịch tháng. '
       'Ô "Lịch âm hôm nay" luôn cập nhật theo giờ Việt Nam. Tết Đinh Mùi rơi vào <b>thứ Bảy 6/2/2027</b>; năm 2026 và 2027 không có tháng nhuận.')

ART = f'''<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">{ANS}</p>
<h2 id="hom-nay">Lịch âm hôm nay: xem mùng mấy, ngày con gì</h2>
<p>Mở trang là thấy ngay ô <b>Lịch âm hôm nay</b> ở đầu phần kết quả. Ngày được lấy theo giờ Việt Nam, không theo múi giờ của máy, nên người ở nước ngoài vẫn thấy đúng ngày âm ở nhà. Ô này trả lời luôn mấy câu hay hỏi: hôm nay mùng mấy, tháng mấy âm, năm gì, ngày con gì, đang ở tiết khí nào. Dòng thứ hai là <b>lịch âm ngày mai</b>, tiện khi cần chuẩn bị cúng rằm hay mùng một.</p>
<p>Bên dưới là phần chi tiết của ngày đang chọn:</p>
<ul><li><b>Âm lịch</b>: ngày/tháng/năm âm. Tháng nhuận được ghi rõ chữ "nhuận".</li>
<li><b>Ngày can chi</b>: tên ngày theo hệ 60 (ví dụ Bính Dần). Địa chi cho biết ngày con gì, Dần là con Hổ.</li>
<li><b>Tháng</b>: can chi của tháng và tháng đủ (30 ngày) hay thiếu (29 ngày).</li>
<li><b>Năm</b>: can chi và con giáp của năm âm lịch, chẳng hạn Bính Ngọ là năm con Ngựa.</li>
<li><b>Tiết khí</b>: một trong 24 tiết của năm, kèm ngày bắt đầu tiết.</li>
<li><b>Trực</b>: một trong 12 trực theo cách xem ngày cổ truyền, để ai cần tra thì có sẵn.</li></ul>
<p>Lịch tháng ở cuối khung giống một tờ lịch vạn niên nhỏ: số to là ngày dương, số nhỏ là ngày âm. Ngày mùng 1 ghi kèm số tháng để dễ thấy chỗ sang tháng mới. Bấm mũi tên để lật tháng, bấm vào ô ngày để xem chi tiết ngày đó.</p>

<h2 id="cach-dung">Cách đổi ngày dương sang âm và âm qua dương</h2>
<h3>Đổi ngày dương sang âm</h3>
<p>Ở tab <b>Dương → Âm</b>, chọn ngày trên lịch. Kết quả hiện ngay, không cần bấm nút. Ví dụ chọn thứ Sáu 18/12/2026 sẽ ra <b>ngày 10 tháng Một (tháng 11) năm Bính Ngọ</b>: ngày Bính Dần, tháng Canh Tý (tháng đủ), tiết Đại tuyết từ 7/12/2026.</p>
<h3>Đổi ngày âm qua dương</h3>
<p>Ở tab <b>Âm → Dương</b>, chọn ngày âm, tháng âm và gõ năm âm. Nhập năm âm lịch theo số, ví dụ năm Đinh Mùi là 2027. Với tháng Chạp, nhớ rằng tháng Chạp năm Bính Ngọ là tháng 12 của năm âm <b>2026</b>, dù phần lớn tháng đó rơi vào tháng 1/2027 dương lịch. Đây là chỗ nhiều người nhập nhầm nhất.</p>
<p>Nếu bạn chọn ngày 30 mà tháng đó chỉ có 29 ngày, công cụ báo "Không có ngày này" thay vì tự đẩy sang tháng sau. Tháng Chạp năm Bính Ngọ là một ví dụ: tháng này thiếu, nên không có ngày 30 Tết.</p>
<h3>Tháng nhuận</h3>
<p>Ô <b>Tháng nhuận</b> chỉ bật lên khi năm đó thật sự có tháng nhuận đúng tháng bạn chọn. Dòng chữ nhỏ bên dưới cho biết năm đó nhuận tháng mấy, hoặc không nhuận. Với giỗ hay sinh nhật rơi vào tháng nhuận, nhiều gia đình vẫn làm vào tháng thường trong những năm không nhuận. Đó là tập quán từng nhà, công cụ chỉ cho bạn cả hai ngày để chọn.</p>

<h2 id="tet">Tết Nguyên đán 2020–2035 rơi vào ngày nào</h2>
<p>Bảng dưới là mùng 1 Tết từng năm, tính theo giờ Hà Nội. Ba năm 2025, 2026, 2027 khớp với ngày âm ghi trong lịch nghỉ Tết chính thức. Năm 2025, nghỉ từ 25/1 (26 tháng Chạp Giáp Thìn) đến 2/2/2025 (mùng 5 Tết Ất Tỵ). Năm 2026, nghỉ từ 14/2 (27 tháng Chạp Ất Tỵ) đến 22/2/2026 (mùng 6 Tết Bính Ngọ). Năm 2027, nghỉ từ 4/2 (28 tháng Chạp Bính Ngọ) đến 10/2/2027 (mùng 5 Tết Đinh Mùi).</p>
{T_TET}
<p>Tết sớm nhất trong bảng là 22/1/2023, muộn nhất là 19/2/2034. Mùng 1 Tết không bao giờ rơi trước khoảng 21/1 hay sau khoảng 20/2 dương lịch. Lý do là tháng 11 âm luôn chứa ngày Đông chí, mà Tết cách đó hai lần trăng mới (ba lần nếu có tháng 11 hoặc 12 nhuận).</p>

<h2 id="le-2027">Các ngày lễ âm lịch năm 2027 (Đinh Mùi)</h2>
{T_LE}
<p>Giỗ Tổ Hùng Vương là ngày lễ được nghỉ có lương. Năm 2026 ngày 10/3 âm lịch là chủ nhật 26/4, nên người lao động được nghỉ bù vào thứ Hai 27/4. Năm 2027 ngày này là thứ Sáu 16/4/2027, không trùng ngày nghỉ hằng tuần. Các ngày còn lại trong bảng không phải ngày nghỉ theo luật, nhưng là ngày nhiều nhà tra lịch âm nhất trong năm.</p>

<h2 id="vi-du">Bốn ví dụ đổi ngày âm dương</h2>
<h3>Ví dụ 1: ngày dương sang âm</h3>
<p>Ngày 18/12/2026 dương lịch là thứ Sáu. Đổi sang âm: <b>10/11/2026</b>, tức ngày 10 tháng Một năm Bính Ngọ. Tháng Một năm này bắt đầu ngày 9/12/2026. Đếm từ đó, 18/12 là ngày thứ 10. Ngày hôm sau, 19/12/2026, là 11/11 âm, ngày Đinh Mão. Can chi ngày tăng đều một bậc mỗi ngày.</p>
<h3>Ví dụ 2: sinh nhật âm lịch</h3>
<p>Một người sinh ngày 20/3/1990. Đổi sang âm được <b>{B[0]}/{B[1]}</b> năm Canh Ngọ. Muốn biết sinh nhật âm năm sau rơi vào ngày nào, chuyển sang tab Âm → Dương, nhập {B[0]} tháng {B[1]} năm 2027: kết quả là <b>{ds(B27)}</b>, một ngày thứ Tư. Năm 2028 ngày này lùi về <b>{ds(B28)}</b>. Sinh nhật âm "trôi" qua lại trên lịch dương khoảng 11 ngày mỗi năm, đến năm có tháng nhuận thì nhảy lại khoảng 19 ngày.</p>
<h3>Ví dụ 3: rằm tháng 6 năm 2025 có hai lần</h3>
<p>Năm Ất Tỵ 2025 nhuận tháng 6. Rằm tháng 6 thường là <b>{ds(N1)}</b>, rằm tháng 6 nhuận là <b>{ds(N2)}</b>. Tháng 7 âm chỉ bắt đầu từ {ds(N3)}. Vì vậy năm 2025 có hai ngày "15 tháng 6" âm lịch, cách nhau 30 ngày dương.</p>
<h3>Ví dụ 4: Tết Trung thu 2027 và tháng 5 nhuận 2028</h3>
<p>Rằm tháng 8 năm Đinh Mùi là <b>{ds(TC27)}</b>, thứ Tư. Sang năm Mậu Thân 2028 có tháng 5 nhuận: tháng 5 thường bắt đầu 24/5/2028, tháng 5 nhuận bắt đầu {ds(N28a)}, tháng 6 bắt đầu {ds(N28b)}. Ai có giỗ trong tháng 5 âm năm 2028 nên kiểm tra kỹ xem gia đình mình làm vào tháng nào.</p>

<h2 id="utc7">Vì sao lịch âm Việt Nam đôi khi khác lịch Trung Quốc</h2>
<p>Âm lịch không phải bảng cố định chép từ đời trước. Mỗi tháng bắt đầu vào ngày có điểm sóc, tức lúc Mặt Trăng nằm giữa Trái Đất và Mặt Trời. Ngày đó là ngày nào thì phụ thuộc vào múi giờ dùng để tính.</p>
<p>Ngày 8/8/1967, Hội đồng Chính phủ ban hành <b>Quyết định 121-CP</b>. Văn bản này quy định nước ta nằm trong múi giờ thứ 7, kinh tuyến gốc 105° Đông đi gần Hà Nội, và âm lịch dùng định ngày Tết, ngày lễ cổ truyền được tính theo giờ chính thức đó. Quyết định có hiệu lực từ 1/1/1968 và giao Nha Khí tượng tính lịch. Năm 2002, <b>Quyết định 134/2002/QĐ-TTg</b> sửa Điều 1, lấy múi giờ thứ 7 theo hệ thống quốc tế làm giờ chính thức của Việt Nam. Trung Quốc tính theo giờ UTC+8, sớm hơn Hà Nội một tiếng.</p>
<p>Một tiếng nghe thì nhỏ. Nhưng nếu điểm sóc rơi vào khoảng 23 giờ đến 24 giờ giờ Bắc Kinh, ở Hà Nội lúc đó mới 22 giờ đến 23 giờ. Thế là tháng mới ở Việt Nam bắt đầu sớm hơn một ngày. Hiếm hơn, Đông chí hay một trung khí rơi đúng khoảng đó, kéo theo chuyện năm nào nhuận, tháng nào nhuận cũng khác. Năm 1985 là trường hợp nổi tiếng: Tết Việt Nam sớm hơn Tết Trung Quốc gần một tháng.</p>
{T_DIFF}
<p>Phần lớn các năm, hai lịch trùng nhau. Nhưng ngay cả năm Tết trùng, vẫn có tháng lệch một ngày, chẳng hạn tháng bắt đầu 14/12/2020 ở Việt Nam. Vì thế công cụ này không dùng thư viện lịch Trung Quốc, mà tự tính lại theo giờ UTC+7. Nếu bạn thấy một ứng dụng nước ngoài ghi ngày âm khác trang này đúng một ngày, nhiều khả năng ứng dụng đó đang dùng UTC+8.</p>

<h2 id="cach-tinh">Âm lịch được tính như thế nào</h2>
<p>Lịch ta thật ra là âm dương lịch: tháng theo Mặt Trăng, năm theo Mặt Trời. Quy tắc tóm gọn như sau.</p>
<ol><li><b>Ngày đầu tháng</b> là ngày (theo giờ Hà Nội) có điểm sóc. Hai lần sóc cách nhau trung bình khoảng 29,53 ngày, nên tháng có 29 hoặc 30 ngày.</li>
<li><b>Tháng 11 âm</b> luôn là tháng chứa ngày Đông chí, khi Mặt Trời ở kinh độ 270°. Đây là mốc để đánh số các tháng còn lại.</li>
<li>Từ tháng 11 năm trước đến tháng 11 năm sau thường có 12 tháng. Nếu có <b>13 tháng</b>, năm đó có tháng nhuận.</li>
<li><b>Tháng nhuận</b> là tháng đầu tiên trong khoảng đó không chứa trung khí nào. Trung khí là các mốc Mặt Trời ở kinh độ chia hết cho 30°: Xuân phân, Cốc vũ, Tiểu mãn, Hạ chí… Tháng nhuận mang số của tháng liền trước nó.</li></ol>
<p>Trang này tính thời điểm sóc bằng công thức trong sách <i>Astronomical Algorithms</i> của Jean Meeus (chương 49, đủ các số hạng hiệu chỉnh), vị trí Mặt Trời theo chương 25, rồi đổi sang giờ UTC+7. Bộ quy tắc trên chính là quy tắc mà Hồ Ngọc Đức đã công bố cho lịch Việt Nam. Toàn bộ phép tính chạy ngay trong trình duyệt của bạn, không gửi dữ liệu đi đâu. Chúng tôi đã đối chiếu từng ngày từ 1901 đến 2100, đổi qua rồi đổi lại đều khớp. Khi chuyển sang UTC+8, các tháng khớp với lịch Trung Quốc của thư viện lunar-javascript, chỉ lệch một tháng năm 2057, là trường hợp điểm sóc rơi sát nửa đêm.</p>
<p>Quyết định 121-CP chỉ áp dụng từ 1/1/1968. Với ngày trước năm đó, trang vẫn tính theo UTC+7, nên ở một vài tháng kết quả có thể lệch một ngày so với tờ lịch in thời ấy.</p>

<h2 id="tiet-khi">24 tiết khí năm 2027</h2>
<p>Tiết khí chia năm theo vị trí Mặt Trời, mỗi tiết cách nhau 15°. Vì theo Mặt Trời nên tiết khí rơi vào gần như cùng ngày dương lịch mỗi năm, chỉ xê dịch một ngày. Nhà nông vẫn dùng chúng để tính mùa vụ, và nhiều người tra Thanh minh để đi tảo mộ.</p>
{T_TK}
<p>Ngày bắt đầu tiết là ngày (giờ Hà Nội) Mặt Trời đi qua mốc kinh độ. Khi mốc rơi sát nửa đêm, lịch in giấy có thể ghi lệch một ngày so với bảng này.</p>

<h2 id="can-chi">Can chi và con giáp: tự tính nhanh</h2>
<p>Tên năm gồm một trong 10 thiên can và một trong 12 địa chi, ghép lại thành vòng 60 năm. Muốn biết can của năm, chỉ cần nhìn số cuối của năm dương tương ứng:</p>
{T_CAN}
<p>Địa chi thì đếm theo vòng 12 con giáp: Tý (Chuột), Sửu (Trâu), Dần (Hổ), Mão (Mèo), Thìn (Rồng), Tỵ (Rắn), Ngọ (Ngựa), Mùi (Dê), Thân (Khỉ), Dậu (Gà), Tuất (Chó), Hợi (Lợn). Năm 2026 là Ngọ, 2027 là Mùi, 2028 là Thân. Người Việt gọi Mão là con Mèo, khác với con Thỏ của lịch Trung Quốc.</p>
<p>Can chi của tháng thì cố định theo năm: tháng Giêng luôn là tháng Dần, can tháng Giêng phụ thuộc can năm. Năm Bính hoặc Tân, tháng Giêng là Canh Dần. Năm Đinh hoặc Nhâm là Nhâm Dần. Năm Mậu hoặc Quý là Giáp Dần. Năm Giáp hoặc Kỷ là Bính Dần. Năm Ất hoặc Canh là Mậu Dần. Can chi ngày chạy liên tục theo vòng 60 ngày, không ngắt khi sang tháng hay sang năm.</p>
<p>Một điều nên nhớ: năm âm lịch bắt đầu từ mùng 1 Tết, không phải 1/1 dương lịch. Bé sinh ngày 20/1/2027 vẫn tuổi Bính Ngọ, chưa phải Đinh Mùi. Khi khai tuổi, xem tử vi hay chọn năm, hãy đổi ngày sinh sang âm trước.</p>
''' + faq_html(FAQ, heading='Câu hỏi thường gặp').replace('<h2 style="margin-top:22px">', '<h2 id="faq" style="margin-top:22px">') + f'''
<p class="note">Nguồn (kiểm tra ngày {CHK}): <a href="https://thuvienphapluat.vn/van-ban/Linh-vuc-khac/Quyet-dinh-121-CP-tinh-lich-quan-ly-lich-cua-Nha-nuoc-18212.aspx" rel="nofollow">Quyết định 121-CP ngày 8/8/1967 về tính lịch và quản lý lịch</a>; <a href="https://thuvienphapluat.vn/van-ban/linh-vuc-khac/quyet-dinh-134-2002-qd-ttg-tinh-lich-quan-ly-lich-sua-doi-quyet-dinh-121-cp-50075.aspx" rel="nofollow">Quyết định 134/2002/QĐ-TTg</a>; <a href="https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/9/10065_vpcp-kgvx_02102026_1-signed.signed.pdf" rel="nofollow">Văn phòng Chính phủ – văn bản 10065/VPCP-KGVX ngày 2/10/2026, đồng ý đề xuất của Bộ Nội vụ về lịch nghỉ Tết 2027</a> và <a href="https://www.vietnamplus.vn/chot-lich-nghi-dip-ngay-van-hoa-viet-nam-2026-tet-nguyen-dan-va-quoc-khanh-nam-2027-post1139707.amp" rel="nofollow">TTXVN – Vietnam+ (ngày âm tương ứng)</a>; <a href="https://hatinh.gov.vn/vi/bai-viet/lich-nghi-tet-nguyen-dan-binh-ngo-2026-va-cac-chi-dao-to-chuc-vui-xuan-don-tet-072633939" rel="nofollow">Cổng TTĐT Hà Tĩnh – lịch nghỉ Tết Bính Ngọ 2026</a>; <a href="https://nhandan.vn/post-848326.html" rel="nofollow">Báo Nhân Dân – Thông báo 6150/TB-BLĐTBXH (Tết Ất Tỵ 2025)</a>; <a href="https://hatinh.gov.vn/vi/bai-viet/lich-nghi-le-gio-to-hung-vuong-304-15-quoc-khanh-29-nam-2026" rel="nofollow">Cổng TTĐT Hà Tĩnh – Giỗ Tổ Hùng Vương 2026</a>; <a href="https://informatik.uni-leipzig.de/~duc/amlich/calrules_en.html" rel="nofollow">Hồ Ngọc Đức – quy tắc tính âm lịch Việt Nam</a>. Các ngày khác trong bài được tính bằng cùng thuật toán với công cụ.</p>'''

KEEP_BOLD = {'thứ Bảy 6/2/2027', '10/11/2026', '31/3/2027', '19/3/2028', '9/7/2025', '8/8/2025', '15/9/2027'}
ART = re.sub(r'<b>(.*?)</b>', lambda m: m.group(0) if m.group(1) in KEEP_BOLD else m.group(1), ART)
TOC = [('form', 'Công cụ đổi ngày'), ('hom-nay', 'Lịch âm hôm nay'), ('cach-dung', 'Cách đổi ngày'), ('tet', 'Tết 2020–2035'),
       ('le-2027', 'Ngày lễ âm lịch 2027'), ('vi-du', 'Ví dụ'), ('utc7', 'Vì sao khác lịch Trung Quốc'), ('cach-tinh', 'Cách tính âm lịch'),
       ('tiet-khi', '24 tiết khí 2027'), ('can-chi', 'Can chi, con giáp'), ('faq', 'Câu hỏi thường gặp')]


def main():
    s = open(os.path.join(ORIG, TEMPLATE), encoding='utf-8').read()
    old = 'https://honglifecalc.com/' + TEMPLATE
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "inLanguage": "vi", "applicationCategory": "UtilitiesApplication", "operatingSystem": "All", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"},
           "publisher": {"@type": "Organization", "name": "Hong Life (홍라이프)", "url": "https://honglifecalc.com/"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "Tất cả máy tính", "item": "https://honglifecalc.com/vn/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇻🇳 Lịch vạn niên · giờ Hà Nội UTC+7</span>'
               f'<h1>{H1}</h1><p>Đổi ngày dương sang âm, âm qua dương (có tháng nhuận) và xem âm lịch hôm nay: mùng mấy, ngày con gì, can chi, tiết khí.</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>Biên soạn <b>Hong Life Calculators</b></span><span>Kiểm tra <b>{CHK}</b></span>'
           '<span>Nguồn <b>QĐ 121-CP, Văn phòng Chính phủ, thuật toán thiên văn Meeus</b></span></div><details class="card hl-toc" open><summary>Nội dung trang</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ART + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>\n?', '', s)
    s = s.replace('Kết quả mang tính tham khảo, không phải tư vấn tài chính.', 'Kết quả mang tính tham khảo.')
    assert 'const AL=' in s and 'id="tab2"' in s and 'id="faq"' in s and 'noindex' not in s
    for w in ('Ngày kết thúc', 'Ngày làm việc (T2', 'tư vấn tài chính', 'id="d1"', 'lãi gộp', 'Số ngày: 49'):
        assert w not in s, w
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
