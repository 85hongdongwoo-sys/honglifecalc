"""페이지별 유사도 검사 (honglifecalc.com)
배포된 사이트(_site)의 sitemap.xml 페이지 + 검색 제외 대기 페이지(build/noindex_list.txt)를 대상으로, 본문 글자(머리말·메뉴·바닥글·스크립트 제외)를
단어 3개(일본어·중국어는 글자 6개) 묶음(shingle)으로 쪼개 MinHash(256)로 페이지끼리 겹치는 비율(자카드 유사도)을 추정한다.
결과: out/sim.json — 페이지마다 '가장 비슷한 페이지'와 그 비율, 50% 이상 겹치는 쌍 목록, 사이트 공통 문구 비율.
사용법: python3 build/sim/similarity.py _site out"""
import json, os, re, sys, time, hashlib
from html.parser import HTMLParser
import numpy as np

SITE, OUT = sys.argv[1], sys.argv[2]
BASE = os.environ.get('SIM_BASE', 'https://honglifecalc.com')
SKIP_TAGS = {'script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer', 'template', 'button', 'select', 'option'}
VOID = {'img','br','input','meta','link','hr','source','col','area','base','wbr','embed','track','path','rect','circle','line','polygon','polyline','ellipse','use','stop','g','text','tspan','title','desc','defs','filter','marker','feturbulence','fecolormatrix','feflood','fecomposite','femerge','femergenode'}
SKIPCLASS = re.compile(r'(hl-dlink|\bnote\b|catbar|\brel\b|xnav|crumb|breadcrumb|sitemap|related|\brd-(?:hd|sb|drawer|after|side|chips|acts|meta|pop|srow|list|kc|bc|note|li|tabs|share|inst|steps3|flow|morep|cin)\b)')  # 새 디자인 공통 틀(머리글·사이드바·사용법·설치·비슷한 계산기·공유)도 내용 아님 (2026-12-24)  # 반복되는 네비·안내 블록은 내용 아님


class Txt(HTMLParser):
    lang = ''
    def __init__(self):
        super().__init__(); self.tagskip = 0; self.stack = []; self.skipat = None; self.parts = []; self.title = ''; self._t = False
    def handle_starttag(self, tag, a):
        if tag == 'title': self._t = True
        if tag == 'html': self.lang = (dict(a).get('lang') or '').strip().lower()
        if tag in SKIP_TAGS: self.tagskip += 1
        if tag in VOID: return
        self.stack.append(tag)
        if self.skipat is None:
            cls = dict(a).get('class', '') or ''
            if SKIPCLASS.search(cls): self.skipat = len(self.stack)
    def handle_startendtag(self, tag, a):
        pass
    def handle_endtag(self, tag):
        if tag == 'title': self._t = False
        if tag in SKIP_TAGS and self.tagskip: self.tagskip -= 1
        if tag in VOID: return
        if tag in self.stack:
            while self.stack:
                if self.stack.pop() == tag: break
        if self.skipat is not None and len(self.stack) < self.skipat: self.skipat = None
    def handle_data(self, d):
        if self._t: self.title += d
        elif self.tagskip == 0 and self.skipat is None: self.parts.append(d)


def page_text(path):
    p = Txt()
    try: p.feed(open(path, encoding='utf-8', errors='ignore').read())
    except Exception: pass
    t = ' '.join(p.parts).lower()
    t = re.sub(r'([\u3040-\u30ff\u4e00-\u9fff])', r' \1 ', t)  # 일본어·중국어는 글자 단위
    # 힌디어 모음 부호(ि ा ् 등)는 \w 가 아니라서 낱말이 조각나 서로 비슷하게 나오던 것 (2026-12-26)
    words = re.findall(r'[\w\u0900-\u0963\u0970-\u097f\u200c\u200d]+', t)
    return p.title.strip(), words, p.lang


# 1) sitemap 페이지
locs = []
HELD = set()  # 지금 보류 중인 쪽: 풀어 줄 때는 자기 글이 충분해야 함 (2026-12-24)
HELD_MIN = 150
HERE = os.path.dirname(os.path.abspath(__file__))
TRONLY = set()
for sm in ['sitemap.xml'] + [f for f in os.listdir(SITE) if f.startswith('sitemap') and f.endswith('.xml') and f != 'sitemap.xml']:
    fp = os.path.join(SITE, sm)
    if os.path.isfile(fp):
        locs += re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', open(fp, encoding='utf-8').read())
NL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'noindex_list.txt')
if os.path.isfile(NL) and BASE == 'https://honglifecalc.com':
    locs += [BASE + l.strip() for l in open(NL, encoding='utf-8') if l.startswith('/')]
# 유사도 문턱 때문에 검색 제외해 둔 페이지(hl-sim-hold 표시)도 다시 재서, 좋아지면 풀리게 한다
for d, _, fs in os.walk(SITE):
    for f in fs:
        if f.endswith('.html'):
            fp = os.path.join(d, f)
            with open(fp, encoding='utf-8', errors='ignore') as fh:
                head = fh.read(6000)
            rel = '/' + os.path.relpath(fp, SITE).replace(os.sep, '/')
            # 안내 글이 없는 번역 공용 쪽(hl:tr)은 원본부터 검색 제외라 열리지 않는다. 남길 쪽 고르기에서 늘 맨 뒤에 둔다
            # (앞에 두면 하루걸러 재질 때마다 같은 언어의 열린 쪽을 밀어냄)
            if '<!--hl:tr' in head and not os.path.isfile(os.path.join(HERE, '..', 'guides', rel.lstrip('/'))):
                TRONLY.add(rel[:-10] if rel.endswith('/index.html') else rel)
            if 'name="hl-sim-hold"' in head:
                locs.append(BASE + (rel[:-10] if rel.endswith('/index.html') else rel))
                HELD.add(rel[:-10] if rel.endswith('/index.html') else rel)
            # 검색에 열려 있는 쪽은 사이트맵에 없어도 늘 잰다. 안 재면 keep 에 없다는 이유로 다음 배포에서 닫히고,
            # 닫히면 다시 재서 열리는 일이 되풀이됨 (2026-12-26)
            elif (BASE == 'https://honglifecalc.com' and 'noindex' not in head and 'http-equiv="refresh"' not in head.lower() and '<head' in head and '{' not in rel
                  and rel.split('/')[1] not in ('assets', 'widget', 'embed', '.well-known', 'provas-pdf') and f != '404.html'):
                locs.append(BASE + (rel[:-10] if rel.endswith('/index.html') else rel))
locs = [u for u in dict.fromkeys(locs) if u.startswith(BASE) and not u.endswith('.xml')]
pages = []
for u in locs:
    rel = u[len(BASE):].split('#')[0].split('?')[0].lstrip('/')
    fp = os.path.join(SITE, rel)
    if rel == '' or rel.endswith('/'): fp = os.path.join(SITE, rel, 'index.html')
    elif not os.path.splitext(rel)[1]: fp = fp + '.html' if os.path.isfile(fp + '.html') else os.path.join(fp, 'index.html')
    if os.path.isfile(fp): pages.append((u[len(BASE):] or '/', fp))
print('sitemap urls', len(locs), 'files found', len(pages))

# 2) 글자 추출 + 사이트 공통 문구(40% 넘는 페이지에 나오는 3단어 묶음) 표시
docs = []
df = {}
for url, fp in pages:
    title, w, lang = page_text(fp)
    # 일본어·중국어는 글자 하나가 한 칸이라 3칸이면 'します' 같은 흔한 말도 겹침으로 셈 → 6칸(다른 말의 낱말 3개쯤). 5% 기준은 그대로 (사용자 결정 2026-12-26)
    k = 6 if lang.startswith(('ja', 'zh')) else 3
    sh = {' '.join(w[i:i + k]) for i in range(max(0, len(w) - k + 1))} or ({' '.join(w)} if w else set())
    docs.append((url, title, len(w), sh))
    for s in sh: df[s] = df.get(s, 0) + 1
N = len(docs)
common = {s for s, c in df.items() if c > 0.4 * N}
print('pages', N, 'boilerplate shingles', len(common))

# 3) MinHash (공통 문구 뺀 본문 기준)
K = 256
rng = np.random.default_rng(7)
A = rng.integers(1, (1 << 61) - 1, K, dtype=np.uint64); B = rng.integers(0, (1 << 61) - 1, K, dtype=np.uint64)
P = np.uint64((1 << 61) - 1)
sig = np.full((N, K), np.iinfo(np.uint64).max, dtype=np.uint64)
info = []
for i, (url, title, nw, sh) in enumerate(docs):
    own = sh - common
    info.append({'u': url, 't': title[:90], 'w': nw, 'own': len(own), 'boiler': round(100 * (len(sh) - len(own)) / max(1, len(sh)))})
    if not own: continue
    h = np.fromiter((int.from_bytes(hashlib.blake2b(s.encode(), digest_size=8).digest(), 'little') >> 3 for s in own), dtype=np.uint64)
    sig[i] = ((np.outer(h, A) + B) % P).min(axis=0)

# 4) 모든 쌍 비교 (덩어리로)
empty = np.array([x['own'] == 0 for x in info])
best = np.zeros(N); bestj = np.full(N, -1)
pairs = []
CH = 200
for s in range(0, N, CH):
    blk = sig[s:s + CH]
    eq = np.zeros((len(blk), N), dtype=np.float32)
    for k in range(K): eq += (blk[:, k][:, None] == sig[:, k][None, :])
    eq /= K
    for r in range(len(blk)):
        i = s + r
        eq[r, i] = 0
        if empty[i]: eq[r, :] = 0; continue
        eq[r, empty] = 0
        j = int(eq[r].argmax()); best[i] = eq[r, j]; bestj[i] = j
        for j2 in np.nonzero(eq[r] >= 0.5)[0]:
            if j2 > i: pairs.append((i, int(j2), round(float(eq[r, j2]), 3)))
    print('rows', min(N, s + CH), '/', N)
for i, x in enumerate(info):
    x['sim'] = round(float(best[i]) * 100); x['to'] = info[bestj[i]]['u'] if bestj[i] >= 0 else None
pairs.sort(key=lambda p: -p[2])

# 5) 검색에 남길 페이지 고르기: 이미 남긴 페이지 모두와 5% 미만으로만 겹치는 페이지만 남긴다 (우선순위 순)
LIMIT = 0.05
GUIDES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guides')
PRI_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'priority.txt')
PRI = {l.strip(): n for n, l in enumerate(open(PRI_F, encoding='utf-8')) if l.startswith('/')} if os.path.isfile(PRI_F) else {}
# 숫자(금액·나이)만 다른 쪽이 한 폴더에 5개 이상이면 금액 쪽은 뒤로, 폴더 대표 쪽은 앞으로 → 금액 쪽은 patch_variants.py 가 대표 쪽에 합침 (2026-12-26)
sys.path.insert(0, HERE)
from amount_groups import groups
_g = groups(SITE); HUBS = set(_g); VAR = {h + f for h, v in _g.items() for f in v}
def tier(u):
    if u in TRONLY: return 9
    if u in VAR: return 8    # 순서: 주요 도구 → 폴더 대표 쪽 → 금액 쪽 (금액 쪽 하나가 대표 쪽을 밀어내던 것 방지)
    if u in HUBS and u not in PRI: return 1.5
    if u in PRI: return -1000 + PRI[u]   # 실제 유입이 있는 페이지 먼저 (build/sim/priority.txt 순서)
    if u == '/' or re.fullmatch(r'/[a-z]{2,3}(-[a-z]+)?/', u): return 0
    if os.path.isfile(os.path.join(GUIDES, u.lstrip('/'))): return 1
    if u.startswith(('/en/', '/us/', '/uk/')): return 2
    if u.startswith('/ko/'): return 3
    return 4
order = sorted(range(N), key=lambda i: (tier(info[i]['u']), -info[i]['own'], info[i]['u']))
# 다른 국가(로케일 폴더) 페이지끼리는 어지간히 다르면(50% 미만) 서로 중복으로 치지 않는다.
# 같은 언어 다른 지역의 거의 동일 페이지(≥50%)는 그대로 중복 처리. hreflang으로 공존해야 할 현지화 페이지의 오탐을 막는다.
XLOC = 0.5
_locid = {}
def _loc(u):
    p = [x for x in u.strip('/').split('/') if x]; l = p[0] if p else ''
    if l not in _locid: _locid[l] = len(_locid)
    return _locid[l]
kept_sig = np.empty((N, K), dtype=np.uint64); kept_loc = np.empty(N, dtype=np.int32); nk = 0
keep, drop = [], []
for i in order:
    if empty[i] or info[i]['own'] < 30 or (info[i]['u'] in HELD and info[i]['own'] < HELD_MIN):
        drop.append(info[i]['u']); continue
    li = _loc(info[i]['u'])
    if nk:
        sims = (kept_sig[:nk] == sig[i]).mean(axis=1)
        diff = (kept_loc[:nk] != li) & (sims < XLOC)   # 다른 국가의 충분히 다른 페이지는 충돌에서 제외
        if diff.any(): sims = np.where(diff, 0.0, sims)
        m = float(sims.max())
    else:
        m = 0.0
    if m < LIMIT:
        kept_sig[nk] = sig[i]; kept_loc[nk] = li; nk += 1; keep.append(info[i]['u']); info[i]['kept_max'] = round(m * 100, 1)
    else:
        drop.append(info[i]['u'])
print('keep', len(keep), 'drop', len(drop))
os.makedirs(OUT, exist_ok=True)
json.dump({'built': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'site': BASE, 'n': N,
           'method': '본문(메뉴·머리말·바닥글 제외)에서 사이트 공통 문구를 빼고, 단어 3개(일본어·중국어는 글자 6개) 묶음이 겹치는 비율(MinHash 256 추정)',
           'limit': LIMIT, 'keep': keep, 'drop': drop,
           'pages': info, 'pairs': [[info[i]['u'], info[j]['u'], v] for i, j, v in pairs[:20000]], 'npairs': len(pairs)},
          open(os.path.join(OUT, 'sim.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('done pairs>=50%', len(pairs))
