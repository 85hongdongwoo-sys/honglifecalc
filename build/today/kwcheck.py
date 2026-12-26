"""검색어 인기 확인 (구글 자동완성 기준) — 앞글자 몇 자만 쳐도 뜨는지 + 함께 뜨는 연관 검색어.
점수 0~1: 1에 가까울수록 짧게 쳐도 뜨는 = 많이 찾는 검색어. 0이면 끝까지 쳐도 안 뜸(검색 적음).
미국판은 환경변수 KW_LANG=us. 나라별: in(인도 영어)·id·br·ru·mx.
사용: python3 kwcheck.py out.json "검색어1" "검색어2" ..."""
import json, os, sys, time, urllib.parse, urllib.request
LANGS = {'us': ('en', 'us'), 'in': ('en', 'in'), 'id': ('id', 'id'), 'br': ('pt-BR', 'br'), 'ru': ('ru', 'ru'), 'mx': ('es-419', 'mx')}
HL, GL = LANGS.get(os.environ.get('KW_LANG', ''), ('ko', 'kr'))
def sugg(q):
    u = 'https://suggestqueries.google.com/complete/search?client=firefox&hl=' + HL + '&gl=' + GL + '&q=' + urllib.parse.quote(q)
    for t in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15).read().decode('utf-8', 'ignore'))[1]
            time.sleep(0.15); return [' '.join(x.split()) for x in r]
        except Exception: time.sleep(2)
    return []
out = []
for kw in sys.argv[2:]:
    kw = ' '.join(kw.split()); hit = None
    for m in range(1, len(kw) + 1):
        r = sugg(kw[:m])
        if kw in r: hit = (m, r.index(kw)); break
    full = sugg(kw)
    sc = round(1 - hit[0] / len(kw) + (10 - hit[1]) / 100, 3) if hit else 0
    out.append({'kw': kw, 'prefix': hit[0] if hit else None, 'rank': hit[1] if hit else None, 'score': sc, 'related': full[:10]})
    print(kw, sc, hit)
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
