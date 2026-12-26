"""/ko/chinese-zodiac-calculator.html — 띠 계산기 보강 (2026-12-18).

이 페이지는 원본 사이트(pkg)에 없고 overlay 에만 있는 손으로 만든 페이지라서, 보강 전 overlay 파일을
build/pages/base/ko_chinese_zodiac.html 로 한 번 저장해 두고 그것을 틀로 쓴다 (ko_grade_calculator.py 와 같은 방식).
실행: python3 build/pages/ko_chinese_zodiac.py  → overlay/ko/chinese-zodiac-calculator.html

계산기 변경 (입력 id zy 유지, 결과 id zemo·ztitle·zsub·zani·zel·zgj·zage·zgood·zbad 유지):
- 버그 1: 양력 연도만으로 띠를 정해서 1월~2월 초(설날·입춘 전) 출생자의 띠·간지가 한 해 뒤로 나왔다
  (예: 2025년 1월 20일생 → 뱀띠로 표시, 실제로는 설날 1월 29일 전이라 갑진년 용띠).
  → 태어난 월(#zm, 선택)·일(#zd, 선택) 입력을 추가하고, 설날(음력 1월 1일) 기준 띠와 입춘 기준(사주 연주) 띠를 따로 보여 준다.
     월·일을 모르면 그해 설날·입춘 날짜를 알려 주고 '1월 1일~설날 전날 출생이면 전해 띠'라고 안내한다.
- 버그 2: '만 나이(올해)' 칸이 실제로는 올해 − 출생연도(= 연 나이)였다. 생일 전이면 만 나이가 1살 많게 나왔다.
  → 월·일이 있으면 오늘 기준 만 나이, 없으면 '연 나이 N세 (만 N−1~N세)'로 표시.
- 설날·입춘 날짜표(1900~2100년)는 아래 Python 천문 계산(Meeus 『Astronomical Algorithms』 신월 49장·태양 황경 25장,
  한국 표준시 UTC+9, 1908.4~1911 · 1954.3.21~1961.8.9 은 UTC+8:30, 동지가 든 달을 11월로 두고 중기 없는 달을 윤달로 하는
  규칙)으로 만들어 JS 에 넣었다. 2024~2028년 설날 5개는 한국천문연구원 자료와 날짜가 모두 같음(assert).
  입춘은 날짜만 표에 넣는다(계산 시각 오차 수 분). 입춘 '당일' 출생이면 시각을 확인하라고 안내하고, 2024~2028년은
  한국천문연구원이 발표한 시각을 보여 준다.
- 궁합(삼합·육합·충) 표는 원래 값 그대로 (전통 풀이로만 표시). 간지 식(연도 끝자리 → 천간, (연도−4) mod 12 → 지지)도 맞아서 유지.
공유 코드: /en/chinese-zodiac-calculator.html 도 같은 연도 전용 inline 계산을 쓰지만, 그 페이지는 'Age this year'로 표시하고
설날 경계 안내 문구가 있어 오표시(만 나이)는 없다. pkg/ 공유 JS 가 아니라서 patch 스크립트는 만들지 않음 — 영어 페이지를
보강할 때 같은 날짜 입력을 넣을 것(보고서에 적음). /ko/zodiac/YYYY-chinese-zodiac.html 의 설날 날짜 중
1944·1954·1958·1966·1988·1997년 6개는 이 계산(한국 표준시)과 하루 다름(중국 날짜를 쓴 것으로 보임) — 공식 확인 못 해서 이 페이지엔
쓰지 않고 보고서에만 적음.

확인한 공식 자료 (2026년 12월 18일):
- 한국천문연구원 천문우주지식정보 '달력자료' (astro.kasi.re.kr/life/post/calendarData):
  2024 갑진년: 음력 1월 1일 = 양력 2월 10일, 설 연휴 2.9~2.11, 입춘 2월 4일 17시 27분
  2025 을사년: 음력 1월 1일 = 1월 29일, 설 연휴 1.28~1.30, 입춘 2월 3일 23시 10분
  2026 병오년: 음력 1월 1일 = 2월 17일, 설 연휴 2.16~2.18, 입춘 2월 4일 5시 2분
  2027 정미년: 음력 1월 1일 = 2월 7일, 설 연휴 2.6~2.8 (+2.9 대체공휴일), 입춘 2월 4일 10시 46분
  2028 무신년: 음력 1월 1일 = 1월 27일, 설 연휴 1.26~1.28, 입춘 2월 4일 16시 31분
  (2027년 달력자료 txt 파일 V1.0a, 2026.6.30 생성 — 같은 값)
- 우주항공청 보도자료 「2027년 월력요항」 발표 (정책브리핑 korea.kr, 2026.6.29): 설날(음 1월 1일) 2027년 2월 7일(일),
  연휴 2.6~2.9, 공휴일 72일, 주5일 근무자 휴일 119일.
- 법제처 보도자료 '만 나이 통일법' 공포 (korea.kr, 2022.12.27): 행정기본법·민법 개정, 2023년 6월 28일 시행,
  특별한 규정이 없으면 법령·계약·공문서의 나이는 만 나이.
- 강남구청 카드뉴스(민법 제158조 개정 문구): '나이는 출생일을 산입하여 만 나이로 계산하고, 연수로 표시한다.
  다만, 1세에 이르지 아니한 경우에는 월수로 표시할 수 있다.'
빼 둔 것 (오늘 공식 확인 못 함): 2023년 이전·2029년 이후 설날·입춘 날짜(본문에 안 씀, 계산기 표에서만 계산값),
연 나이를 계속 쓰는 개별 법(청소년보호법·병역법 등) 목록, 빠른년생 입학 제도가 바뀐 연도, 1950~60년대 한국 표준시 변경 날짜의 공식 근거.
"""
import datetime as D
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from enrich_lib import table, TBL_CSS, TOP_CSS  # noqa: E402

BASE = os.path.join(HERE, 'base', 'ko_chinese_zodiac.html')
OUT = os.path.join(HERE, '..', '..', 'overlay', 'ko', 'chinese-zodiac-calculator.html')
P = '/ko/chinese-zodiac-calculator.html'
CHK = '2026년 12월 18일'

TITLE = '띠 계산기 2027 – 몇년생 무슨 띠? 설날·입춘 기준, 띠 순서·나이표'
DESC = ('태어난 해와 생일로 띠·간지·만 나이를 계산해요. 1~2월생은 설날·입춘 전인지까지 확인. '
        '2027년 정미년 붉은 양띠, 2026년 병오년, 띠 순서·궁합 표 포함.')
SUMMARY = ('2027년은 정미년 ‘붉은 양띠’ 해예요. 민속 기준으로는 설날인 <b>2027년 2월 7일</b>부터, 사주에서 쓰는 입춘 기준으로는 '
           '2월 4일 10시 46분부터 양띠가 돼요(한국천문연구원 자료). 띠는 출생연도에서 4를 빼고 12로 나눈 나머지(0 쥐 … 11 돼지)로 '
           '정하지만, 1월~2월 초에 태어났다면 설날·입춘 전인지 날짜로 따로 확인해야 해요.')

# ---------------- 천문 계산 (설날·입춘 표) ----------------
R = math.radians


def jd_to_dt(jd): return D.datetime(2000, 1, 1, 12) + D.timedelta(days=jd - 2451545.0)
def dt_to_jd(dt): return 2451545.0 + (dt - D.datetime(2000, 1, 1, 12)).total_seconds() / 86400


def deltat(y):  # Espenak & Meeus 다항식 (초)
    if y < 1920:
        t = y - 1900; return -2.79 + 1.494119 * t - 0.0598939 * t * t + 0.0061966 * t ** 3 - 0.000197 * t ** 4
    if y < 1941:
        t = y - 1920; return 21.20 + 0.84493 * t - 0.076100 * t * t + 0.0020936 * t ** 3
    if y < 1961:
        t = y - 1950; return 29.07 + 0.407 * t - t * t / 233 + t ** 3 / 2547
    if y < 1986:
        t = y - 1975; return 45.45 + 1.067 * t - t * t / 260 - t ** 3 / 718
    if y < 2005:
        t = y - 2000; return 63.86 + 0.3345 * t - 0.060374 * t * t + 0.0017275 * t ** 3 + 0.000651814 * t ** 4 + 0.00002373599 * t ** 5
    if y < 2050:
        t = y - 2000; return 62.92 + 0.32217 * t + 0.005589 * t * t
    return -20 + 32 * ((y - 1820) / 100) ** 2 - 0.5628 * (2150 - y)


def newmoon(k):
    T = k / 1236.85
    jde = 2451550.09766 + 29.530588861 * k + 0.00015437 * T ** 2 - 0.000000150 * T ** 3 + 0.00000000073 * T ** 4
    E = 1 - 0.002516 * T - 0.0000074 * T * T
    M = R(2.5534 + 29.10535670 * k - 0.0000014 * T ** 2 - 0.00000011 * T ** 3)
    Mp = R(201.5643 + 385.81693528 * k + 0.0107582 * T ** 2 + 0.00001238 * T ** 3 - 0.000000058 * T ** 4)
    F = R(160.7108 + 390.67050284 * k - 0.0016118 * T ** 2 - 0.00000227 * T ** 3 + 0.000000011 * T ** 4)
    O = R(124.7746 - 1.56375588 * k + 0.0020672 * T ** 2 + 0.00000215 * T ** 3)
    s = math.sin
    c = (-0.40720 * s(Mp) + 0.17241 * E * s(M) + 0.01608 * s(2 * Mp) + 0.01039 * s(2 * F) + 0.00739 * E * s(Mp - M)
         - 0.00514 * E * s(Mp + M) + 0.00208 * E * E * s(2 * M) - 0.00111 * s(Mp - 2 * F) - 0.00057 * s(Mp + 2 * F)
         + 0.00056 * E * s(2 * Mp + M) - 0.00042 * s(3 * Mp) + 0.00042 * E * s(M + 2 * F) + 0.00038 * E * s(M - 2 * F)
         - 0.00024 * E * s(2 * Mp - M) - 0.00017 * s(O) - 0.00007 * s(Mp + 2 * M) + 0.00004 * s(2 * Mp - 2 * F)
         + 0.00004 * s(3 * M) + 0.00003 * s(Mp + M - 2 * F) + 0.00003 * s(2 * Mp + 2 * F) - 0.00003 * s(Mp + M + 2 * F)
         + 0.00003 * s(Mp - M + 2 * F) - 0.00002 * s(Mp - M - 2 * F) - 0.00002 * s(3 * Mp + M) + 0.00002 * s(4 * Mp))
    A = [299.77 + 0.107408 * k - 0.009173 * T * T, 251.88 + 0.016321 * k, 251.83 + 26.651886 * k, 349.42 + 36.412478 * k,
         84.66 + 18.206239 * k, 141.74 + 53.303771 * k, 207.14 + 2.453732 * k, 154.84 + 7.306860 * k, 34.52 + 27.261239 * k,
         207.19 + 0.121824 * k, 291.34 + 1.844379 * k, 161.72 + 24.198154 * k, 239.56 + 25.513099 * k, 331.55 + 3.592518 * k]
    W = [0.000325, 0.000165, 0.000164, 0.000126, 0.000110, 0.000062, 0.000060, 0.000056, 0.000047, 0.000042, 0.000040,
         0.000037, 0.000035, 0.000023]
    c += sum(w * math.sin(R(a)) for w, a in zip(W, A))
    return jde + c - deltat(2000 + k / 12.3685) / 86400


def sunlon(jd_ut):
    jde = jd_ut + deltat(2000 + (jd_ut - 2451545) / 365.25) / 86400
    T = (jde - 2451545) / 36525
    L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T
    M = R(357.52911 + 35999.05029 * T - 0.0001537 * T * T)
    C = (1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M) + 0.000289 * math.sin(3 * M)
    return (L0 + C - 0.00569 - 0.00478 * math.sin(R(125.04 - 1934.136 * T))) % 360


def term(y, lon, m, d):
    jd = dt_to_jd(D.datetime(y, m, d))
    for _ in range(50):
        diff = (lon - sunlon(jd) + 180) % 360 - 180
        jd += diff / 360 * 365.2422
        if abs(diff) < 1e-7:
            break
    return jd


def local(jd):
    u = jd_to_dt(jd)
    half = D.datetime(1908, 4, 1) <= u < D.datetime(1912, 1, 1) or D.datetime(1954, 3, 21) <= u < D.datetime(1961, 8, 10)
    return u + (D.timedelta(hours=8, minutes=30) if half else D.timedelta(hours=9))


ZQ = [(0, 3, 20), (30, 4, 20), (60, 5, 21), (90, 6, 21), (120, 7, 23), (150, 8, 23), (180, 9, 23), (210, 10, 23),
      (240, 11, 22), (270, 12, 22), (300, 1, 20), (330, 2, 19)]


def seollal(y):
    s0, s1 = local(term(y - 1, 270, 12, 21)).date(), local(term(y, 270, 12, 21)).date()
    nms, k = [], round((y - 2 - 2000) * 12.3685) - 2
    while True:
        d = local(newmoon(k)).date()
        if d.year > y + 1:
            break
        if d.year >= y - 2:
            nms.append(d)
        k += 1
    a11, b11 = max(d for d in nms if d <= s0), max(d for d in nms if d <= s1)
    seg = [d for d in nms if a11 <= d <= b11]
    zq = sorted({local(term(yy, lon, m, dd)).date() for yy in (y - 1, y) for lon, m, dd in ZQ})
    leap_done, months = False, []
    for i in range(len(seg) - 1):
        has = any(seg[i] <= z < seg[i + 1] for z in zq)
        lp = len(seg) == 14 and not has and not leap_done
        leap_done = leap_done or lp
        if not lp:
            months.append(seg[i])
    return months[2]  # 11월 → 12월 → 정월


def ipchun(y): return local(term(y, 315, 2, 4))


KASI = {  # 한국천문연구원 달력자료 (2026-12-18 확인): 설날, 설 연휴, 입춘 시각, 간지
    2024: (D.date(2024, 2, 10), '2월 9일~11일', '2월 4일 17:27', '갑진'),
    2025: (D.date(2025, 1, 29), '1월 28일~30일', '2월 3일 23:10', '을사'),
    2026: (D.date(2026, 2, 17), '2월 16일~18일', '2월 4일 05:02', '병오'),
    2027: (D.date(2027, 2, 7), '2월 6일~8일 (+9일 대체공휴일)', '2월 4일 10:46', '정미'),
    2028: (D.date(2028, 1, 27), '1월 26일~28일', '2월 4일 16:31', '무신'),
}
YRS = range(1900, 2101)
SEOL = {y: seollal(y) for y in YRS}
IPD = {y: ipchun(y).day for y in YRS}
for y, v in KASI.items():
    assert SEOL[y] == v[0], (y, SEOL[y])
    assert f'2월 {IPD[y]}일' == v[2].split(' ')[0] + ' ' + v[2].split(' ')[1], (y, IPD[y])
assert all(D.date(y, 1, 21) <= SEOL[y] <= D.date(y, 2, 20) for y in YRS)
SEOL_S = ''.join(f'{d.month}{d.day:02d}' for d in (SEOL[y] for y in YRS))
IP_S = ''.join(str(IPD[y]) for y in YRS)

# ---------------- 간지·띠 (페이지 식과 같음) ----------------
STEM = '경신임계갑을병정무기'
STEM_H = '庚辛壬癸甲乙丙丁戊己'
BR = '자축인묘진사오미신유술해'
BR_H = '子丑寅卯辰巳午未申酉戌亥'
ANI = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지']
ENG = ['Rat', 'Ox', 'Tiger', 'Rabbit', 'Dragon', 'Snake', 'Horse', 'Goat (Sheep)', 'Monkey', 'Rooster', 'Dog', 'Pig']
ELEM = dict(zip('갑을병정무기경신임계', '목목화화토토금금수수'))
COLOR = {'목': '푸른', '화': '붉은', '토': '황금', '금': '흰', '수': '검은'}
GOOD = [[4, 8, 1], [5, 9, 0], [6, 10, 11], [7, 11, 10], [0, 8, 9], [1, 9, 8], [2, 10, 7], [3, 11, 6], [0, 4, 5], [1, 5, 4], [2, 6, 3], [3, 7, 2]]
BAD = [6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5]


def gz(y):
    st = STEM[y % 10]; ai = (y - 4) % 12
    return dict(st=st, br=BR[ai], ai=ai, ani=ANI[ai], el=ELEM[st], col=COLOR[ELEM[st]], gj=st + BR[ai])


for y, v in KASI.items():
    assert gz(y)['gj'] == v[3]
assert gz(1993)['gj'] == '계유' and gz(2000)['gj'] == '경진' and gz(1984)['gj'] == '갑자'


def zyear(y, m, d, ip_time=None):
    """(설날 기준 연도, 입춘 기준 연도) — 페이지 JS 와 같은 규칙. 입춘 당일은 ip_time(시:분)과 출생 시각 비교 대신 None."""
    s = SEOL[y]
    folk = y - 1 if (m, d) < (s.month, s.day) else y
    ipd = IPD[y]
    saju = y - 1 if (m, d) < (2, ipd) else y
    return folk, saju


def label(y):
    g = gz(y)
    return f'{g["gj"]}년 {g["col"]} {g["ani"]}띠'


# 1~2월생 예시 (KASI 날짜 범위 안)
EX = [
    ('2024년 2월 4일 오후 3시', 2024, 2, 4, '입춘 2월 4일 17:27보다 앞 → 사주도 아직 계묘년'),
    ('2025년 1월 20일', 2025, 1, 20, '설날 1월 29일보다 앞'),
    ('2025년 2월 1일', 2025, 2, 1, '설날(1월 29일)은 지났고 입춘(2월 3일 23:10)은 아직'),
    ('2026년 2월 10일', 2026, 2, 10, '입춘(2월 4일)은 지났고 설날(2월 17일)은 아직'),
    ('2027년 2월 5일', 2027, 2, 5, '입춘(2월 4일 10:46)은 지났고 설날(2월 7일)은 아직'),
    ('2028년 1월 30일', 2028, 1, 30, '설날(1월 27일)은 지났고 입춘(2월 4일 16:31)은 아직'),
]
ex_rows = []
for txt, y, m, d, why in EX:
    f, s = zyear(y, m, d)
    if txt.startswith('2024년 2월 4일'):
        s = 2023  # 입춘 당일, 17:27 전 출생
    ex_rows.append([txt, why, label(f), label(s)])
assert ex_rows[1][2] == '갑진년 푸른 용띠' and ex_rows[2][2] == '을사년 푸른 뱀띠' and ex_rows[2][3] == '갑진년 푸른 용띠'
assert ex_rows[3][2] == '을사년 푸른 뱀띠' and ex_rows[3][3] == '병오년 붉은 말띠'
assert ex_rows[4][2] == '병오년 붉은 말띠' and ex_rows[4][3] == '정미년 붉은 양띠'
assert ex_rows[5][2] == '무신년 황금 원숭이띠' and ex_rows[5][3] == '정미년 붉은 양띠'
assert ex_rows[0][2] == '계묘년 검은 토끼띠' and ex_rows[0][3] == '계묘년 검은 토끼띠'

# ---------------- 표 ----------------
def kd(d): return f'{d.year}년 {d.month}월 {d.day}일'


boundary_t = table(['해', '간지·띠', '설날 (음력 1월 1일)', '설 연휴', '입춘 (한국 시각)'],
                   [[f'{y}년', label(y), kd(v[0]), v[1], v[2]] for y, v in KASI.items()])

order_rows = []
for i in range(12):
    ys = [y for y in range(1948, 2032) if (y - 4) % 12 == i]
    order_rows.append([f'{i + 1}. {ANI[i]}띠 ({BR[i]}·{BR_H[i]})', ENG[i], ', '.join(str(y) for y in ys),
                       ', '.join(f'{2027 - y}' for y in ys if y <= 2027)])
order_t = table(['순서·띠 (지지)', '영어', '해당 연도 (1948~2031)', '2027년 연 나이 (세)'], order_rows)

color_t = table(['연도 끝자리', '천간', '오행', '띠 앞에 붙는 색', '예'],
                [['4, 5', '갑(甲)·을(乙)', '목', '푸른', '2024 갑진 푸른 용, 2025 을사 푸른 뱀'],
                 ['6, 7', '병(丙)·정(丁)', '화', '붉은', '2026 병오 붉은 말, 2027 정미 붉은 양'],
                 ['8, 9', '무(戊)·기(己)', '토', '황금(누런)', '2028 무신 황금 원숭이, 2019 기해 황금 돼지'],
                 ['0, 1', '경(庚)·신(辛)', '금', '흰', '2020 경자 흰 쥐, 2021 신축 흰 소'],
                 ['2, 3', '임(壬)·계(癸)', '수', '검은', '2022 임인 검은 호랑이, 2023 계묘 검은 토끼']])
for y, c in ((2024, '푸른'), (2026, '붉은'), (2028, '황금'), (2019, '황금'), (2020, '흰'), (2022, '검은'), (2023, '검은')):
    assert gz(y)['col'] == c

age_rows = []
for y in (1960, 1972, 1984, 1990, 1996, 2000, 2010, 2020):
    g = gz(y)
    age_rows.append([f'{y}년생 ({g["gj"]}, {g["ani"]}띠)', f'{2026 - y}세', f'{2026 - y - 1}세 / {2026 - y}세', f'{2027 - y}세',
                     f'{2027 - y - 1}세 / {2027 - y}세'])
age_t = table(['출생', '2026년 연 나이', '2026년 만 나이 (생일 전 / 후)', '2027년 연 나이', '2027년 만 나이 (생일 전 / 후)'], age_rows)

gh_t = table(['띠', '삼합 (같은 무리)', '육합 (짝)', '충 (정반대)'],
             [[f'{ANI[i]}띠', '·'.join(ANI[j] for j in sorted([i] + GOOD[i][:2], key=lambda j: [0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7, 11].index(j))),
               ANI[GOOD[i][2]], ANI[BAD[i]]] for i in range(12)])

calc_ex = [(1993, '닭'), (1988, '용'), (2003, '양'), (2027, '양')]
for y, a in calc_ex:
    assert ANI[(y - 4) % 12] == a

# ---------------- 본문 ----------------
A = []
A.append('<h2 id="when">띠는 언제 바뀌나요 — 설날 기준과 입춘 기준</h2>')
A.append('<p>달력이 1월 1일로 넘어가도 띠는 그대로예요. 띠가 바뀌는 날은 쓰는 사람에 따라 둘로 갈려요.</p>')
A.append('<p><b>설날 기준</b>은 우리가 보통 말하는 띠예요. 음력 1월 1일, 그러니까 설날에 새 띠가 시작돼요. '
         '“너 무슨 띠야?”라고 물을 때, 가족끼리 띠를 셀 때 대부분 이 기준이에요. 음력 생일을 쓰는 사람이라면 음력 연도가 곧 띠의 연도라서 더 간단해요.</p>')
A.append('<p><b>입춘 기준</b>은 사주명리에서 써요. 사주에서는 해의 간지(연주)가 24절기 중 하나인 입춘에 바뀐다고 봐요. '
         '입춘은 태양의 위치로 정해지는 날이라 해마다 양력 2월 3일~5일 무렵에 와요. 설날은 달의 모양(초하루)으로 정해져서 1월 하순~2월 중순 사이를 오가고요. '
         '그래서 두 기준 사이에 낀 며칠~보름 남짓에 태어난 사람은 “띠는 뱀띠인데 사주로는 용띠 해” 같은 일이 생겨요.</p>')
A.append('<p>아래는 한국천문연구원 달력자료로 확인한 최근 5년의 날짜예요. 입춘 시각은 한국 표준시예요.</p>')
A.append(boundary_t)
A.append('<p>2025년처럼 입춘이 2월 3일 밤 11시 10분에 오는 해도 있어서, “입춘은 항상 2월 4일”이라고 외우면 틀릴 수 있어요. '
         '2027년 설 연휴는 2월 6일(토)~8일(월)이고, 설 연휴가 주말과 겹쳐 2월 9일(화)이 대체공휴일이에요(우주항공청 2027년 월력요항).</p>')

A.append('<h2 id="how">띠 계산법, 쉽게 하는 법</h2>')
A.append('<p>암산으로 하려면 이렇게 하세요. 태어난 해에서 <b>4를 빼고 12로 나눈 나머지</b>를 봐요. '
         '나머지가 0이면 쥐, 1이면 소, 2 호랑이, 3 토끼, 4 용, 5 뱀, 6 말, 7 양, 8 원숭이, 9 닭, 10 개, 11 돼지예요.</p>')
A.append('<ul><li>1993년생: 1993 − 4 = 1989, 1989 ÷ 12 = 165 나머지 9 → 닭띠</li>'
         '<li>1988년생: 1984 ÷ 12 = 165 나머지 4 → 용띠</li>'
         '<li>2003년생: 1999 ÷ 12 = 166 나머지 7 → 양띠</li>'
         '<li>2027년생: 2023 ÷ 12 = 168 나머지 7 → 양띠 (2003년생과 24살 차이, 두 바퀴)</li></ul>')
A.append('<p>왜 4를 빼냐면, 서기 4년이 갑자년(쥐띠)이었기 때문이에요. 거기서부터 12년마다 쥐띠가 돌아와요. '
         '60갑자의 앞글자(천간)는 연도 끝자리만 보면 돼요. 0 경, 1 신, 2 임, 3 계, 4 갑, 5 을, 6 병, 7 정, 8 무, 9 기. '
         '2027년은 끝자리 7이라 ‘정’, 띠는 양(미)이라 정미년이에요.</p>')
A.append('<p>이 셈법은 3월~12월생에게는 그대로 맞아요. 1월생과 2월 초·중순생만 위의 설날·입춘 날짜를 한 번 더 봐야 해요. '
         '위 계산기에 태어난 월·일을 넣으면 그 확인까지 자동으로 해 줘요.</p>')

A.append('<h2 id="janfeb">1월·2월생 띠, 실제 날짜로 보기</h2>')
A.append('<p>양력 연도만 넣는 띠 계산기가 가장 자주 틀리는 곳이 여기예요. 같은 해 같은 달에 태어나도 며칠 차이로 띠가 달라져요. '
         '아래 예시는 모두 이 계산기로 넣어 본 결과이고, 날짜는 한국천문연구원 자료 기준이에요.</p>')
A.append(table(['태어난 날', '판단 근거', '띠 (설날 기준)', '사주 연주 (입춘 기준)'], ex_rows))
A.append('<p>2024년 2월 4일 오후 3시에 태어난 아이는 입춘 당일이지만 입춘 시각(17시 27분)보다 먼저 태어났어요. '
         '그래서 사주로도 아직 계묘년이에요. 같은 날 저녁 6시에 태어났다면 사주 연주는 갑진년이 돼요. 입춘 당일 출생이면 날짜만으로는 판단이 안 되고 태어난 시각이 필요해요.</p>')
A.append('<p>흔한 착각 하나. “2월생이면 무조건 그 해 띠”도 아니에요. 2026년은 설날이 2월 17일이라 2월 16일생까지는 아직 을사년 뱀띠예요. '
         '반대로 2028년은 설날이 1월 27일이라 1월 말에 태어나도 벌써 원숭이띠예요.</p>')

A.append('<h2 id="fast">빠른년생 띠는 어떻게 세나요</h2>')
A.append('<p>빠른년생은 1월·2월에 태어나 한 해 위 학년과 학교를 같이 다닌 사람을 부르는 말이에요. 친구들과 띠가 다르다고 헷갈려하는 경우가 많은데, '
         '띠는 학년이 아니라 <b>태어난 날짜</b>로 정해져요.</p>')
A.append('<p>예를 들어 “빠른 25년생”이라도 2025년 1월 29일(설날) 전에 태어났다면 갑진년 용띠라서 2024년생 친구들과 띠가 같아요. '
         '1월 29일 이후에 태어났다면 을사년 뱀띠예요. 빠른년생 상당수가 1월생이라 친구들과 같은 띠인 경우가 꽤 있지만, 2월생은 해마다 설날 날짜에 따라 갈려요.</p>')

A.append('<h2 id="order">띠 순서와 연도별 띠 표</h2>')
A.append('<p>띠 순서는 쥐·소·호랑이·토끼·용·뱀·말·양·원숭이·닭·개·돼지예요. 지지로는 자·축·인·묘·진·사·오·미·신·유·술·해. '
         '“자축인묘 진사오미 신유술해”로 끊어 외우면 편해요. 아래 표에서 내 출생연도를 찾고 오른쪽 칸에서 2027년 연 나이를 볼 수 있어요. '
         '1~2월생은 위에서 설명한 대로 바로 앞 칸(전해) 띠일 수 있어요.</p>')
A.append(order_t)
A.append('<p>띠를 영어로 말할 때는 보통 “Chinese zodiac sign” 또는 “I was born in the Year of the Dragon”처럼 써요. 양띠는 Goat와 Sheep 둘 다 써요.</p>')

A.append('<h2 id="age">띠 나이 — 연 나이와 만 나이</h2>')
A.append('<p>“무슨 띠야?” 다음에 꼭 나오는 질문이 “그럼 몇 살이야?”예요. 나이를 세는 방법이 두 가지라서 헷갈리기 쉬워요.</p>')
A.append('<p><b>연 나이</b>는 올해 연도에서 태어난 연도를 뺀 값이에요. 생일과 상관없이 1월 1일에 모두 같이 한 살을 먹어요. '
         '<b>만 나이</b>는 생일이 지나야 한 살이 늘어요. 2023년 6월 28일부터 시행된 개정 민법·행정기본법에 따라, 다른 특별한 규정이 없으면 법령·계약·공문서의 나이는 만 나이로 봐요. '
         '민법 제158조는 “나이는 출생일을 산입하여 만 나이로 계산하고, 연수로 표시한다”고 적고 있어요.</p>')
A.append('<p>예전 계산기는 ‘만 나이’ 칸에 사실 연 나이를 보여 주고 있었어요. 지금은 생일(월·일)을 넣으면 오늘 기준 만 나이를, 안 넣으면 연 나이와 만 나이 범위를 같이 보여 줘요.</p>')
A.append(age_t)
A.append('<p>같은 띠끼리는 연 나이가 정확히 12의 배수로 차이 나요. 24살, 36살 차이 나는 띠동갑이 그래서 생겨요. '
         '다만 1~2월생은 띠가 전해 것일 수 있으니, “띠동갑”이라고 단정하기 전에 생일을 확인해 보세요.</p>')

A.append('<h2 id="color">띠 색깔의 의미 — 붉은 말, 붉은 양, 황금 원숭이</h2>')
A.append('<p>“붉은 말의 해”, “황금 돼지띠” 같은 말은 천간에서 나와요. 천간마다 오행이 정해져 있고, 오행마다 전통적으로 짝지은 색이 있어요. '
         '그래서 색은 연도 끝자리만 보면 알 수 있어요. 이건 전통 풀이이고, 색이 사람의 성격이나 운을 정한다는 근거는 없어요.</p>')
A.append(color_t)
A.append('<p>2026년 병오년과 2027년 정미년은 둘 다 천간이 ‘화’라서 연달아 붉은 해예요. 2028년 무신년은 ‘토’라서 황금(누런) 원숭이띠라고 불러요.</p>')

A.append('<h2 id="y2027">2027년 정미년, 2026년 병오년</h2>')
A.append('<p>2026년은 병오년, 붉은 말띠 해예요. 설날 기준으로는 2026년 2월 17일부터 2027년 2월 6일까지 태어난 아이가 말띠예요. '
         '2026년 1월 1일~2월 16일에 태어났다면 을사년 뱀띠예요.</p>')
A.append('<p>2027년은 정미년, 붉은 양띠 해예요. 설날 기준 시작일은 <b>2027년 2월 7일</b>이고, 2028년 설날(1월 27일) 전날인 2028년 1월 26일까지 태어나는 아이가 양띠예요. '
         '사주 연주로는 2027년 2월 4일 10시 46분부터 2028년 2월 4일 16시 31분 입춘 전까지가 정미년이에요. '
         '출산 예정일이 2027년 1월~2월 초라면 아이 띠가 말띠일 수도, 양띠일 수도 있다는 뜻이에요.</p>')

A.append('<h2 id="gunghap">띠 궁합 (전통 풀이)</h2>')
A.append('<p>계산기에 나오는 “잘 맞는 띠”와 “상극인 띠”는 십이지의 전통 배치에서 나온 풀이예요. 과학적으로 검증된 것은 아니니 재미로만 보세요.</p>')
A.append('<p>삼합은 네 칸씩 떨어진 세 띠를 한 무리로 묶은 거예요. 육합은 둘씩 짝을 지은 거고요. 충은 12개를 시계처럼 둥글게 놓았을 때 정반대(6칸 차이)에 있는 띠예요.</p>')
A.append(gh_t)

A.append('<h2 id="accuracy">이 계산기가 날짜를 정하는 방법</h2>')
A.append('<p>설날과 입춘 날짜는 1900년부터 2100년까지 천문 계산으로 미리 구해 계산기에 넣었어요. 달이 해와 같은 방향에 오는 순간(합삭)이 든 날을 음력 초하루로, '
         '태양이 황경 315도에 오는 순간을 입춘으로 보고 한국 표준시로 날짜를 정했어요. 2024~2028년 날짜는 한국천문연구원 자료와 모두 같았어요.</p>')
A.append('<p>합삭이 자정 가까이에 있으면 나라마다 설날이 하루 다를 수 있어요. 한국 날짜와 중국 날짜가 갈리는 해가 실제로 있어요. '
         '오래전 해에 1월 하순~2월 중순에 태어났다면, 마지막 확인은 한국천문연구원 천문우주지식정보의 음양력 변환으로 해 보세요. '
         '입춘 당일 출생이면 시각이 필요해서 계산기가 두 경우를 모두 보여 줘요.</p>')

ARTICLE = ''.join(A)

FAQ = [
    ('띠는 언제 바뀌나요? 1월 1일인가요?',
     '아니요. 보통 말하는 띠는 설날(음력 1월 1일)에 바뀌어요. 사주에서는 입춘(양력 2월 3~5일 무렵)에 해의 간지가 바뀐다고 봐요. 2027년은 설날이 2월 7일, 입춘이 2월 4일 10시 46분이에요.'),
    ('2027년은 무슨 띠예요?',
     '정미년, 붉은 양띠예요. 설날 기준으로 2027년 2월 7일부터 2028년 1월 26일까지 태어난 사람이 양띠예요. 2027년 1월 1일~2월 6일 출생은 병오년 말띠예요.'),
    ('2026년생은 무슨 띠예요?',
     '2026년 2월 17일(설날) 이후 출생이면 병오년 붉은 말띠, 1월 1일~2월 16일 출생이면 을사년 푸른 뱀띠예요.'),
    ('1월생, 2월생은 전년도 띠인가요?',
     '1월생은 설날 전에 태어난 경우가 많아 전해 띠인 경우가 흔하지만, 2025년(설날 1월 29일)이나 2028년(1월 27일)처럼 설날이 이른 해엔 1월 말생이 이미 그 해 띠예요. 2월생도 설날 전이면 전해 띠예요. 계산기에 월·일을 넣으면 정확히 나와요.'),
    ('띠 계산은 음력으로 해요, 양력으로 해요?',
     '띠는 음력 해를 따라가요. 음력 생일을 알면 음력 출생 연도가 곧 띠의 연도예요. 양력 생일만 알면 그 해 설날 날짜와 비교해서, 설날 전이면 전해 띠로 보면 돼요.'),
    ('띠 계산할 때 입춘 기준은 언제 써요?',
     '사주명리에서 연주(해의 간지)를 정할 때 써요. 이때는 입춘 시각 전에 태어나면 전해 간지예요. 일상에서 “무슨 띠야?”라고 할 때는 대부분 설날 기준이에요.'),
    ('빠른년생은 띠를 어떻게 말해요?',
     '학년과 상관없이 태어난 날짜로 정해요. 예를 들어 2025년 1월 20일생은 빠른 25년생이라도 설날(1월 29일) 전이라 갑진년 용띠예요.'),
    ('띠 순서 외우는 법이 있나요?',
     '쥐·소·호랑이·토끼·용·뱀·말·양·원숭이·닭·개·돼지 순서예요. 지지로 “자축인묘 진사오미 신유술해”를 네 글자씩 끊어 외우면 쉬워요. 출생연도에서 4를 빼고 12로 나눈 나머지가 0이면 쥐, 11이면 돼지예요.'),
    ('호랑이띠, 원숭이띠는 몇 년생이에요?',
     '호랑이띠는 1950·1962·1974·1986·1998·2010·2022년생, 원숭이띠는 1956·1968·1980·1992·2004·2016년생이고 다음 원숭이띠 해는 2028년(설날 1월 27일 시작)이에요. 1~2월생은 설날 날짜를 확인하세요.'),
    ('띠 궁합은 믿을 만한가요?',
     '삼합·육합·충은 전통 풀이일 뿐 과학적 근거는 없어요. 재미로 보는 정도가 좋아요.'),
    ('띠를 영어로 뭐라고 해요?',
     '“Chinese zodiac sign”이라고 하고, “I was born in the Year of the Horse”처럼 말해요. 쥐 Rat, 소 Ox, 호랑이 Tiger, 토끼 Rabbit, 용 Dragon, 뱀 Snake, 말 Horse, 양 Goat 또는 Sheep, 원숭이 Monkey, 닭 Rooster, 개 Dog, 돼지 Pig예요.'),
]

SRC = ('<p style="font-size:13px;color:#5B6B82;margin-top:18px">출처 (2026년 12월 18일 확인): '
       '<a href="https://astro.kasi.re.kr/life/post/calendarData?search_year=2027" rel="nofollow">한국천문연구원 천문우주지식정보 달력자료</a> '
       '(2024~2028년 음력 1월 1일, 설 연휴, 24절기 입춘 시각, 연도 간지), '
       '<a href="https://m.korea.kr/briefing/pressReleaseView.do?newsId=156768474" rel="nofollow">우주항공청 「2027년 월력요항」 발표 (2026.6.29)</a>, '
       '<a href="https://m.korea.kr/briefing/pressReleaseView.do?newsId=156544810" rel="nofollow">법제처 ‘만 나이 통일법’ 공포 (2022.12.27)</a>, '
       '<a href="https://www.law.go.kr/법령/민법" rel="nofollow">국가법령정보센터 민법 제158조</a>. '
       '1900~2100년 설날·입춘 날짜는 천문 계산값이에요(2024~2028년은 위 자료와 일치 확인). 궁합·띠 색깔은 전통 풀이예요.</p>')

TOC = [('form', '띠 계산기'), ('when', '띠 바뀌는 날: 설날 vs 입춘'), ('how', '띠 계산법 쉽게'), ('janfeb', '1월·2월생 예시'),
       ('fast', '빠른년생 띠'), ('order', '띠 순서·연도표'), ('age', '띠 나이 (연 나이·만 나이)'), ('color', '띠 색깔 의미'),
       ('y2027', '2027 정미년·2026 병오년'), ('gunghap', '띠 궁합'), ('accuracy', '날짜 계산 방법'), ('faq', '자주 묻는 질문')]

# ---------------- 계산기 ----------------
TOOL = '''<section class="z-tool" id="form">
  <div class="z-row">
    <div class="z-field"><label for="zy">태어난 해 (양력)</label><input id="zy" type="number" inputmode="numeric" min="1900" max="2100" placeholder="예: 1993"></div>
    <div class="z-field z-sm"><label for="zm">월 (선택)</label><select id="zm"><option value="">모름</option>__MONTHS__</select></div>
    <div class="z-field z-sm"><label for="zd">일 (선택)</label><input id="zd" type="number" inputmode="numeric" min="1" max="31" placeholder="예: 15"></div>
    <div class="z-field" style="flex:0 0 auto;min-width:0"><button class="z-btn" id="zgo" type="button">띠 보기</button></div>
  </div>
  <p class="z-note" style="margin-top:8px">양력 생일을 넣어 주세요. 1월~2월생은 월·일까지 넣어야 설날·입춘 전인지 판단할 수 있어요.</p>
  <div class="z-res" id="zres" aria-live="polite">
    <div class="z-card"><div class="z-emoji" id="zemo">🐓</div><div class="z-main"><b id="ztitle">—</b><span id="zsub">—</span></div></div>
    <ul class="z-facts">
      <li><em>띠 (설날 기준)</em><b id="zani">—</b></li>
      <li><em>오행·색</em><b id="zel">—</b></li>
      <li><em>60갑자 간지</em><b id="zgj">—</b></li>
      <li><em>사주 연주 (입춘 기준)</em><b id="zip">—</b></li>
      <li><em id="zagel">나이</em><b id="zage">—</b></li>
    </ul>
    <div class="z-match"><div class="mg"><em>잘 맞는 띠(삼합·육합, 전통 풀이): </em><span id="zgood">—</span></div><div class="mb"><em>상극인 띠(충, 전통 풀이): </em><span id="zbad">—</span></div></div>
    <p class="z-note" id="znote"></p>
  </div>
</section>
'''.replace('__MONTHS__', ''.join(f'<option value="{m}">{m}월</option>' for m in range(1, 13)))

JS = '''<script>
(function(){
  var ANI=[["쥐","🐀"],["소","🐂"],["호랑이","🐅"],["토끼","🐇"],["용","🐉"],["뱀","🐍"],["말","🐎"],["양","🐐"],["원숭이","🐒"],["닭","🐓"],["개","🐕"],["돼지","🐖"]];
  var STEM=["경","신","임","계","갑","을","병","정","무","기"]; // 연도 끝자리 -> 천간 (2000=경진)
  var BR=["자","축","인","묘","진","사","오","미","신","유","술","해"]; // (연도-4)%12 -> 지지 (0=자=쥐)
  var ELEM={"갑":"목","을":"목","병":"화","정":"화","무":"토","기":"토","경":"금","신":"금","임":"수","계":"수"};
  var COL={"목":"푸른","화":"붉은","토":"황금","금":"흰","수":"검은"};
  var GOOD=[[4,8,1],[5,9,0],[6,10,11],[7,11,10],[0,8,9],[1,9,8],[2,10,7],[3,11,6],[0,4,5],[1,5,4],[2,6,3],[3,7,2]];
  var BAD =[6,7,8,9,10,11,0,1,2,3,4,5];
  // 1900~2100년 설날(양력 M+DD)과 입춘 날짜(2월 D일): 천문 계산값, 2024~2028년은 한국천문연구원 자료와 같음
  var Y0=1900, SEOL="__SEOL__", IPD="__IPD__";
  var IPT={2024:"17시 27분",2025:"23시 10분",2026:"5시 2분",2027:"10시 46분",2028:"16시 31분"}; // 한국천문연구원 입춘 시각
  function seol(y){var s=SEOL.substr((y-Y0)*3,3);return [+s.charAt(0),+s.substr(1)];}
  function ipd(y){return +IPD.charAt(y-Y0);}
  function gz(y){var ai=((y-4)%12+12)%12, st=STEM[((y%10)+10)%10], el=ELEM[st];
    return {y:y, ai:ai, ani:ANI[ai][0], emo:ANI[ai][1], st:st, br:BR[ai], gj:st+BR[ai], el:el, col:COL[el]};}
  function lab(g){return g.gj+'년 '+g.col+' '+g.ani+'띠';}
  function run(){
    var y=parseInt(document.getElementById('zy').value,10);
    if(!y||y<1900||y>2100){return;}
    var m=parseInt(document.getElementById('zm').value,10)||0, d=parseInt(document.getElementById('zd').value,10)||0;
    if(m&&d){var t=new Date(Date.UTC(y,m-1,d)); if(t.getUTCMonth()!==m-1){d=0;}}
    var S=seol(y), I=ipd(y), known=m&&d, md=m*100+d, note='', ipTxt;
    var fy=y, sy=y;
    if(known){
      if(md<S[0]*100+S[1]) fy=y-1;
      if(md<200+I) sy=y-1;
    }
    var g=gz(fy);
    document.getElementById('zemo').textContent=g.emo;
    document.getElementById('ztitle').textContent=(known?(y+'년 '+m+'월 '+d+'일생'):(y+'년생'))+' · '+g.col+' '+g.ani+'띠';
    document.getElementById('zsub').textContent=g.gj+'년 ('+g.st+'·'+g.br+') · 설날 기준';
    document.getElementById('zani').textContent=g.ani+'띠 '+g.emo;
    document.getElementById('zel').textContent=g.el+' ('+g.st+') · '+g.col;
    document.getElementById('zgj').textContent=g.gj+'년';
    if(!known){ipTxt=lab(gz(y))+' (입춘 '+y+'년 2월 '+I+'일 이후 출생)';}
    else if(m===2&&d===I){ipTxt='입춘 당일: '+(IPT[y]?IPT[y]+' ':'입춘 시각 ')+'전 출생이면 '+gz(y-1).gj+'년, 이후면 '+gz(y).gj+'년';}
    else {ipTxt=lab(gz(sy));}
    document.getElementById('zip').textContent=ipTxt;
    var now=new Date(), ny=now.getFullYear(), age;
    if(known){age=ny-y-((now.getMonth()+1)*100+now.getDate()<md?1:0);
      document.getElementById('zagel').textContent='만 나이 (오늘 기준)';
      document.getElementById('zage').textContent=age<0?'아직 태어나기 전':'만 '+age+'세 · 연 나이 '+(ny-y)+'세';}
    else {document.getElementById('zagel').textContent='나이 ('+ny+'년)';
      document.getElementById('zage').textContent=y>ny?'아직 태어나기 전':(y===ny?'만 0세 · 연 나이 0세':'연 나이 '+(ny-y)+'세 · 만 '+(ny-y-1)+'~'+(ny-y)+'세');}
    document.getElementById('zgood').textContent=GOOD[g.ai].map(function(i){return ANI[i][0]+ANI[i][1];}).join(', ');
    document.getElementById('zbad').textContent=ANI[BAD[g.ai]][0]+ANI[BAD[g.ai]][1];
    var sd=y+'년 설날은 '+S[0]+'월 '+S[1]+'일, 입춘은 2월 '+I+'일'+(IPT[y]?' '+IPT[y]:'')+'이에요. ';
    if(!known){note=sd+'1월 1일~'+(S[1]>1?S[0]+'월 '+(S[1]-1)+'일':'1월 31일')+'에 태어났다면 설날 전이라 '+lab(gz(y-1))+'예요. 월·일을 넣으면 정확히 계산해요.';}
    else if(m===2&&d===I){note=sd+'입춘 당일에 태어나서 사주 연주는 태어난 시각에 따라 달라요. 일상에서 쓰는 띠(설날 기준)는 '+lab(g)+'예요.';}
    else if(fy!==sy){note=sd+'설날과 입춘 사이에 태어나서 일상에서 쓰는 띠(설날 기준)와 사주 연주(입춘 기준)가 달라요.';}
    else if(fy!==y){note=sd+'설날 전에 태어나서 양력 연도보다 한 해 앞의 띠예요.';}
    else {note=sd;}
    document.getElementById('znote').textContent=note;
    document.getElementById('zres').classList.add('on');
  }
  document.getElementById('zgo').addEventListener('click',run);
  ['zy','zd'].forEach(function(id){document.getElementById(id).addEventListener('keydown',function(e){if(e.key==='Enter')run();});});
  document.getElementById('zm').addEventListener('change',function(){if(document.getElementById('zres').classList.contains('on'))run();});
})();
</script>'''.replace('__SEOL__', SEOL_S).replace('__IPD__', IP_S)
assert len(SEOL_S) == 201 * 3 and len(IP_S) == 201

EXTRA_CSS = ('<style id="zc-css">.z-sm{flex:0 1 110px;min-width:92px}.z-facts li b{word-break:keep-all;overflow-wrap:anywhere}'
             '.z-note{word-break:keep-all}</style>')


def faq_block(faq):
    return '<h2 id="faq" style="margin-top:22px">자주 묻는 질문</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)


if __name__ == '__main__':
    h = open(BASE, encoding='utf-8').read()
    h = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, h, count=1)
    strip = lambda x: re.sub('<[^>]+>', '', x)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}
    h, n = re.subn(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
                   lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', h, count=1, flags=re.S)
    assert n == 1
    h = h.replace('<header class="top"><h1>띠 <b>계산기</b></h1><p class="sub">태어난 해를 넣으면 12간지 띠, 오행, 60갑자 간지, 만 나이, 잘 맞는 띠와 상극 띠를 바로 알려드려요.</p></header>',
                  '<header class="top"><h1>띠 <b>계산기</b></h1><p class="sub">태어난 해와 생일로 띠, 60갑자 간지, 오행·색, 나이를 알려 줘요. '
                  '1~2월생은 설날·입춘 전인지까지 따져요.</p></header>', 1)
    assert '1~2월생은 설날·입춘 전인지까지' in h
    h, n = re.subn(r'<section class="z-tool">.*?</section>\n', lambda m: TOOL, h, count=1, flags=re.S)
    assert n == 1
    sm = {}
    try:
        sm = json.load(open(os.path.join(HERE, '..', 'summaries.json'), encoding='utf-8'))
    except Exception:
        pass
    box = (f'<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6;color:#1D1D1F">{sm[P]}</p>' if P in sm else '')
    art = '<article class="card help">' + TBL_CSS + box + ARTICLE + faq_block(FAQ) + SRC + '</article>\n'
    h, n = re.subn(r'<section class="card help">.*?</section>\n', lambda m: art, h, count=1, flags=re.S)
    assert n == 1
    h, n = re.subn(r'<script>\n\(function\(\)\{\n  var ANI=.*?</script>', lambda m: JS, h, count=1, flags=re.S)
    assert n == 1
    by = ('<div class="hl-by" style="margin:0 0 12px"><span>작성 <b>홍라이프 계산기</b></span><span>확인일 <b>' + CHK + '</b></span>'
          '<span>출처 <b>한국천문연구원 달력자료, 우주항공청 월력요항, 법제처</b></span></div>')
    h = h.replace('<section class="z-tool" id="form">\n', '<section class="z-tool" id="form">\n' + by, 1)
    assert by in h
    top = ('<!--hl:deep-->'
           '<details class="card hl-toc" open><summary>이 페이지에서</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in TOC) + '</ol></details>')
    h = h.replace('<section class="z-tool" id="form">', top + '<section class="z-tool" id="form">', 1)
    h = h.replace('</head>', TOP_CSS + EXTRA_CSS + '</head>', 1)
    h = h.replace('<div>결과는 전통 민속과 간지 계산에 기반한 참고용입니다.</div>',
                  '<div>띠·간지는 달력 계산, 궁합·색 풀이는 전통 민속이에요. 참고용으로 보세요.</div>', 1)
    open(OUT, 'w', encoding='utf-8').write(h)
    for r in ex_rows:
        print(r)
    print(len(TITLE), len(DESC), os.path.abspath(OUT))
