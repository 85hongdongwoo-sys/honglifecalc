"""숨긴 얇은 페이지로 가는 링크 끊기 + 첫 화면 정리 — 배포 때 실행 (2026-12-15, 애드센스 심사 대비).

1) 모든 페이지에서 아래로 가는 링크를 없앤다(목록 항목·카드는 통째로, 문장 속 링크는 글자만 남김):
   - 이동 안내 페이지(patch_variants.py 가 만든 것)
   - 검색 제외(noindex) 이면서 기계 번역(hl:tr) 이거나 본문 2,000자 미만인 페이지
   예외: 개인정보처리방침·오류 신고·문의·이용약관·소개·편집 원칙, 폴더 첫 페이지(…/).
2) 나라·언어 첫 화면(…/index.html)의 분야 탭(section.hlu-p)은 분야마다 링크 40개까지만
   (검색에 열린 페이지 먼저). 첫 줄의 '분야 전체 보기' 링크는 그대로.
3) 맨 앞 첫 화면(/)의 '나라별 계산기'를 지역별로 접고 펴는 목차(details)로 바꾼다
   (patch_hub_fold.py 와 같은 hf-fam 카드 모양). 나라 찾기 칸에 글자를 넣으면 맞는 지역이 자동으로 펼쳐진다.
반드시 patch_simgate.py·patch_variants.py 뒤에 실행. 멱등.
Usage: python3 build/patch_cutlinks.py _site"""
import os, re, sys, posixpath
import multiprocessing
Pool = multiprocessing.get_context("fork").Pool

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
NOIDX = re.compile(r'<meta name="(?:robots|googlebot)" content="[^"]*noindex', re.I)
KEEP = {'/privacy.html', '/report-error.html', '/contact.html', '/terms.html', '/about.html', '/editorial-policy.html'}
KEEP_RX = re.compile(r'/(privacy|report-error|contact|terms|about|about-site|editorial-policy)\.html$')
CAP = 40


def rel(p):
    r = '/' + os.path.relpath(p, root).replace(os.sep, '/')
    return r[:-10] if r.endswith('/index.html') else r


def text_len(s):
    m = re.search(r'<main\b.*?</main>', s, re.S)
    b = m.group(0) if m else s
    b = re.sub(r'<(script|style|noscript|form|select|nav|header|footer)\b[^>]*>.*?</\1>', ' ', b, flags=re.S | re.I)
    b = re.sub(r'<[^>]+>', ' ', b)
    b = re.sub(r'&[a-z#0-9]+;', ' ', b)
    return len(re.sub(r'\s+', ' ', b).strip())




def status(p):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception:
        return None
    r = rel(p)
    moved = '<!--hl:moved-->' in s
    ni = bool(NOIDX.search(s))
    bad = moved or (ni and ('hl:tr' in s or text_len(s) < 2000))
    if r.endswith('/') or r in KEEP or KEEP_RX.search(r):
        bad = moved
    return r, bad, ni, moved


try:
    NAVER = set(x[len('https://honglifecalc.com'):] for x in re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(root, 'sitemap-naver.xml'), encoding='utf-8').read()))
except Exception:
    NAVER = set()
files = [os.path.join(d, f) for d, _, fn in os.walk(root) for f in fn if f.endswith('.html')]
with Pool(8) as P:
    st = [x for x in P.map(status, files, chunksize=300) if x]
MOVED = {r for r, _, _, mv in st if mv}
BAD = {r for r, b, _, _ in st if b and (r not in NAVER or r in MOVED)}
IDX = {r for r, _, ni, _ in st if not ni} | (NAVER - MOVED)

HREF = re.compile(r'href="(?:https://honglifecalc\.com)?(/[^"#?]*)(?:[#?][^"]*)?"')


def norm(h):
    return h[:-10] if h.endswith('/index.html') else h


RAWHREF = re.compile(r'href="([^"]*)"')


def resolve(raw, page):
    """href → 사이트 안 절대 경로 (상대 경로 포함). 바깥 링크면 None."""
    h = raw.split('#', 1)[0].split('?', 1)[0]
    if not h or h.startswith(('mailto:', 'tel:', 'javascript:', 'data:')):
        return None
    if h.startswith('https://honglifecalc.com'):
        h = h[len('https://honglifecalc.com'):] or '/'
    elif '://' in h or h.startswith('//'):
        return None
    if not h.startswith('/'):
        base = page if page.endswith('/') else posixpath.dirname(page) + '/'
        tail = h.endswith('/') or h in ('.', '..')
        h = posixpath.normpath(base + h) + ('/' if tail else '')
        h = h.replace('//', '/')
    return norm(h)


def cut(s, page):
    hs = {raw for raw in set(RAWHREF.findall(s)) if resolve(raw, page) in BAD}
    if not hs:
        return s, 0
    n = 0
    for raw in hs:
        hp = 'href="' + re.escape(raw) + '"'
        s, k1 = re.subn(r'<link\b[^>]*' + hp + r'[^>]*>', '', s)
        s, k2 = re.subn(r'<li\b[^>]*>\s*<a\b[^>]*' + hp + r'[^>]*>(?:(?!</a>).)*</a>\s*</li>', '', s, flags=re.S)

        def a_rep(m):
            inner = m.group(1)
            # 표 칸 안의 링크는 글자를 남긴다 (금액 칸이 통째로 비던 것, 2026-12-26)
            if re.search(r'<t[dh]\b[^>]*>\s*(?:<(?:b|strong)>\s*)?$', m.string[max(0, m.start() - 200):m.start()]):
                return inner
            if re.search(r'<(b|span|img|div|strong|small|svg)\b', inner):
                return ''
            # 문장 속 링크(앞뒤에 글자가 붙어 있음)만 글자를 남기고, 목록·메뉴·칩처럼 혼자 있는 링크는 통째로 지움
            pre = m.string[max(0, m.start() - 200):m.start()].rstrip()
            post = m.string[m.end():m.end() + 200].lstrip()
            alone = (not pre or pre.endswith('>')) and (not post or post.startswith('<'))
            return '' if alone else inner
        s, k3 = re.subn(r'<a\b[^>]*' + hp + r'[^>]*>((?:(?!</a>).)*)</a>', a_rep, s, flags=re.S)
        n += k1 + k2 + k3
    return s, n


def cap_panels(s):
    def one(m):
        ul = m.group(0)
        lis = re.findall(r'<li\b.*?</li>', ul, re.S)
        if len(lis) <= CAP:
            return ul
        first, rest = lis[0], lis[1:]
        def ok(li):
            h = HREF.search(li)
            return bool(h) and norm(h.group(1)) in IDX
        good = [li for li in rest if ok(li)]
        other = [li for li in rest if not ok(li)]
        keep = set(id(x) for x in (good + other)[:CAP - 1])
        kept = [li for li in rest if id(li) in keep]
        head = re.match(r'<ul\b[^>]*>', ul).group(0)
        return head + first + ''.join(kept) + '</ul>'
    s = re.sub(r'<ul class="hlu-chips[^"]*"[^>]*>.*?</ul>', lambda m: one(m), s, flags=re.S)
    # '(영어) · 632' 처럼 원래 개수를 적은 표시는 실제로 보이는 개수로
    s = re.sub(r'(<p class="hlu-enh">[^<]*?·\s*)\d+(</p>\s*<ul class="hlu-chips[^"]*"[^>]*>(.*?)</ul>)',
               lambda m: m.group(1) + str(len(re.findall(r'<li\b', m.group(3)))) + m.group(2), s, flags=re.S)
    return s


KO_SUB = re.compile(r'<a class="sublink" data-group="([^"]*)" href="([^"]*)"[^>]*>.*?</a>\s*', re.S)


def cap_ko(s):
    """한국어 첫 화면 분야 탭의 숨은 링크(sublink)도 분야마다 40개까지 (검색에 열린 페이지 먼저)"""
    i = s.find('<nav class="tabs" aria-label="계산기 선택"')
    if i < 0:
        return s
    j = s.find('</nav>', i)
    b = s[i:j]
    items = list(KO_SUB.finditer(b))
    by = {}
    for m in items:
        by.setdefault(m.group(1), []).append(m)
    drop = set()
    for g, ms in by.items():
        if len(ms) <= CAP:
            continue
        ok = [m for m in ms if m.group(2).endswith('/')] + [m for m in ms if not m.group(2).endswith('/') and resolve(m.group(2), '/ko/') in IDX]
        other = [m for m in ms if m not in ok]
        keep = set(id(m) for m in (ok + other)[:CAP])
        drop |= {id(m) for m in ms if id(m) not in keep}
    if not drop:
        return s
    out, last = [], 0
    for m in items:
        if id(m) in drop:
            out.append(b[last:m.start()]); last = m.end()
    out.append(b[last:])
    return s[:i] + ''.join(out) + s[j:]


FOLD_JS = ('<script>(function(){var q=document.getElementById("cq");if(!q)return;q.addEventListener("input",function(){'
           'var v=q.value.trim().toLowerCase(),n=0;document.querySelectorAll("#countries details.hf-fam").forEach(function(d){var m=0;'
           'd.querySelectorAll(".grid a").forEach(function(a){var ok=!v||a.dataset.k.indexOf(v)>-1;a.hidden=!ok;if(ok)m++;});'
           'd.hidden=!m;d.open=!!v&&m>0;n+=m;});document.getElementById("cq0").hidden=n>0;});})();</script>')


def fold_countries(s):
    i = s.find('<section class="card" id="countries">')
    if i < 0 or 'hf-cty' in s:
        return s
    e = s.find('</section>', i)
    blk = s[i:e]

    def rg(m):
        name, grid = m.group(1), m.group(2)
        flags = ''.join(re.findall(r'<b>(\S+)', grid))
        cnt = grid.count('<a ')
        return ('<details class="hf-fam hf-cty"><summary><b class="hf-n">' + name +
                '<small style="display:block;font-weight:400;font-size:15px;letter-spacing:1px;margin-top:2px">' + flags + '</small></b>'
                '<span>' + str(cnt) + '</span></summary>' + grid.replace('<div class="grid">', '<div class="grid" style="padding:12px">', 1) + '</details>')
    new, k = re.subn(r'<h3 class="rg"[^>]*>(.*?)</h3>\s*(<div class="grid">.*?</div>)', rg, blk, flags=re.S)
    if not k:
        return s
    new = new.replace('<details class="hf-fam hf-cty">', '<div class="hf-wrap" style="margin-top:8px"><details class="hf-fam hf-cty">', 1)
    new = new.replace('<p hidden="" id="cq0"', '</div><p hidden="" id="cq0"', 1)
    s = s[:i] + new + s[e:]
    # 기존 찾기 스크립트(h3 를 숨기던 것) 교체
    s = re.sub(r'<script>\(function\(\)\{var q=document\.getElementById\("cq"\).*?</script>', lambda m: FOLD_JS, s, count=1, flags=re.S)
    return s


def tidy(s):
    """링크를 지워 비게 된 접는 목록·칩 묶음 정리, 접는 목록의 개수 표시 갱신"""
    def fam(m):
        blk = m.group(0)
        n = len(re.findall(r'<li\b', blk))
        if n == 0:
            return ''
        return re.sub(r'(<summary>.*?<span>)\d+(</span></summary>)', lambda k: k.group(1) + str(n) + k.group(2), blk, count=1, flags=re.S)
    s = re.sub(r'<details class="hf-fam">(?:(?!</details>).)*</details>', fam, s, flags=re.S)
    # 칩이 모두 사라진 '금액 고르기' 같은 카드는 통째로 지움
    def sec(m):
        b = m.group(0)
        if re.search(r'<div class="chips">\s*</div>', b) and '<a ' not in b and '<input' not in b and '<table' not in b:
            return ''
        return b
    s = re.sub(r'<section class="card sec">(?:(?!</?section).)*</section>', sec, s, flags=re.S)
    s = re.sub(r'<div class="chips">\s*</div>', '', s)
    return s


def work(p):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception:
        return 0
    if '<!--hl:moved-->' in s:
        return 0
    o = s
    s, n = cut(s, rel(p))
    if n:
        s = tidy(s)
    if p.endswith('index.html') and 'class="hlu-chips' in s:
        s = cap_panels(s)
    if os.path.abspath(p) == os.path.abspath(os.path.join(root, 'ko', 'index.html')):
        s = cap_ko(s)
    if os.path.abspath(p) == os.path.abspath(os.path.join(root, 'index.html')):
        s = fold_countries(s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    return n


with Pool(8) as P:
    res = P.map(work, files, chunksize=300)
print('cutlinks: bad targets', len(BAD), '| links removed', sum(res), '| pages changed', sum(1 for x in res if x))
