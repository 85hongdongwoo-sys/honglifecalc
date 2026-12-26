# 스미스소니언 세계 화산 프로그램(GVP) 「Volcanoes of the World」 홀로세 화산 목록 → out/geo/volcanoes.json (작게 줄인 공용 자료 1개)
# GitHub Actions(volcano-data.yml)에서 돈다. 이용 조건: GVP 자료는 CC0(https://volcano.si.edu/gvp_termsofuse.cfm),
# 인용 방식: https://volcano.si.edu/gvp_cite.cfm — 판 번호·날짜·DOI 를 그 쪽에서 읽어 meta 에 넣는다(못 읽으면 2026-12 확인 값).
# 사용: python3 build/geo/fetch_volcano.py out            (내려받기)
#       python3 build/geo/fetch_volcano.py out --from rows.json   (시험: GVP 칸 이름 그대로인 행 목록 파일로 만들기)
import json, os, re, sys, time, urllib.request

OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else 'out', 'geo')
UA = {'User-Agent': 'Mozilla/5.0 (honglifecalc.com volcano map; data refresh once a week)'}
WFS = 'https://webservices.volcano.si.edu/geoserver/GVP-VOTW/ows'
LAYER = 'GVP-VOTW:Smithsonian_VOTW_Holocene_Volcanoes'
# maxFeatures/count: 지도 서버 기본 개수 제한에 잘려 일부만 오는 것 막기
URLS = [WFS + '?service=WFS&version=1.0.0&request=GetFeature&typeName=' + LAYER + '&maxFeatures=10000&outputFormat=application/json',
        WFS + '?service=WFS&version=2.0.0&request=GetFeature&typeNames=' + LAYER + '&count=10000&outputFormat=application/json']
CITE = 'https://volcano.si.edu/gvp_cite.cfm'
# 2026-12-19 에 인용 쪽에서 확인한 값 (읽기 실패 때만 씀)
META0 = {'ver': '5.4.1', 'date': '15 Nov 2026', 'year': '2026', 'doi': 'https://doi.org/10.5479/si.GVP.VOTW5-2026.5.4', 'compiler': 'Venzke, E.'}


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()


def norm_type(s):
    s = (s or '').strip().lower()
    s = re.sub(r'\((?:s|es)\)', '', s).replace('?', '').strip()
    return re.sub(r'\s+', ' ', s) or 'unknown'


def pick(d, *names):
    low = {re.sub(r'[\s_()]+', '', k).lower(): v for k, v in d.items()}
    for n in names:
        k = re.sub(r'[\s_()]+', '', n).lower()
        if k in low and low[k] not in (None, ''):
            return low[k]
    return None


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def year(x):
    """GVP: 정수 해(서기 전은 음수). 'Unknown'·빈칸 → None. '8300 BCE' 같은 글자도 읽음"""
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return int(x)
    s = str(x).strip()
    m = re.match(r'^(-?\d+)\s*(BCE|BC|CE|AD)?$', s, re.I)
    if not m:
        return None
    y = int(m.group(1))
    return -abs(y) if (m.group(2) or '').upper() in ('BCE', 'BC') else y


def rows_from_wfs():
    last = None
    for u in URLS:
        try:
            j = json.loads(get(u))
            rows = [f.get('properties') or {} for f in j.get('features', [])]
            if len(rows) >= 1000:
                return rows
            last = 'only %d features' % len(rows)  # 빈 응답이면 다음 주소로
            print('WFS short', u[:90], last)
        except Exception as e:  # 다음 주소로
            last = e
            print('WFS fail', u[:90], e)
    raise SystemExit('GVP download failed: %s' % last)


def cite_meta():
    m = dict(META0)
    try:
        h = get(CITE).decode('utf-8', 'ignore')
        a = re.search(r'Global Volcanism Program,\s*(\d{4})\.\s*\[Database\]\s*Volcanoes of the World\s*\(v\.\s*([\d.]+);\s*(\d{1,2} \w{3} \d{4})\)', h)
        d = re.search(r'https?://doi\.org/10\.5479/si\.GVP\.VOTW[\w.\-]+', h)
        c = re.search(r'compiled by ([^<.]+\.(?: [A-Z]\.)*)', h)
        if a:
            m.update(year=a.group(1), ver=a.group(2), date=a.group(3))
        if d:
            m['doi'] = d.group(0).replace('http://', 'https://')
        if c:
            m['compiler'] = c.group(1).strip()
        m['cite_read'] = bool(a and d)
    except Exception as e:
        print('cite page fail', e)
        m['cite_read'] = False
    return m


def build(rows, meta):
    C, T, V = [], [], []
    ci, ti = {}, {}
    for r in rows:
        vn = pick(r, 'Volcano_Number', 'Volcano Number', 'VolcanoNumber')
        name = pick(r, 'Volcano_Name', 'Volcano Name', 'VolcanoName')
        lat, lon = num(pick(r, 'Latitude')), num(pick(r, 'Longitude'))
        if vn is None or not name or lat is None or lon is None:
            continue
        cty = str(pick(r, 'Country') or '').strip() or 'Unknown'
        ty = norm_type(pick(r, 'Primary_Volcano_Type', 'Primary Volcano Type', 'PrimaryVolcanoType'))
        el = num(pick(r, 'Elevation', 'Elevation (m)', 'Elevation_m'))
        ly = year(pick(r, 'Last_Eruption_Year', 'Last Eruption Year', 'LastEruptionYear', 'Last Known Eruption'))
        if cty not in ci:
            ci[cty] = len(C); C.append(cty)
        if ty not in ti:
            ti[ty] = len(T); T.append(ty)
        V.append([int(num(vn)), str(name).strip(), ci[cty], ti[ty], round(lat, 3), round(lon, 3), None if el is None else int(round(el)), ly])
    V.sort(key=lambda x: x[0])
    if len(V) < 1000:
        raise SystemExit('too few volcanoes: %d (expected about 1,300) — not publishing' % len(V))
    meta = dict(meta, n=len(V), fetched=time.strftime('%Y-%m-%d', time.gmtime()), src='https://volcano.si.edu/', licence='CC0')
    return {'meta': meta, 'c': C, 't': T, 'v': V}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if '--from' in sys.argv:
        rows = json.load(open(sys.argv[sys.argv.index('--from') + 1], encoding='utf-8'))
        meta = dict(META0, cite_read=False)
    else:
        rows = rows_from_wfs()
        meta = cite_meta()
    j = build(rows, meta)
    s = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
    open(os.path.join(OUT, 'volcanoes.json'), 'w', encoding='utf-8').write(s)
    print('volcanoes.json', len(s), 'bytes,', j['meta']['n'], 'volcanoes,', len(j['c']), 'countries,', len(j['t']), 'types:', j['t'])
    print('citation', j['meta'])
