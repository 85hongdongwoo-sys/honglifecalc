"""한국(/ko/) 전용 앞 단계 (2026-12-27) — 데이터 파일 "prep": "prep_ko" 일 때 patch_redesign.run() 이 쪽 목록을 읽기 전에 부른다.
한국어 쪽은 다른 나라와 틀이 달라(머리글이 .wrap 안에 있거나 div.hero, 꼬리말이 .wrap 안, 첫 화면은 탭 계산기 28개가 든 한 화면)
엔진이 아는 모양으로 맞춰 준다. 제목·설명·h1·구조화 데이터·표·본문 글은 바꾸지 않는다.
 1) 머리글: div.hero → header.hero, 제목·한 줄 설명 밖의 기준일·안내는 본문 맨 위 div.rd-asof 로 옮겨 남김 (id 도 그대로)
 2) 꼬리말: .wrap 안에 있던 <footer> 를 .wrap 밖으로
 3) '전체 계산기' 목록(nav.calc-index): 접고 펴는 칸 안에 (링크 그대로)
 4) 로고 줄이 없는 쪽(시계·채점·가계부·소개·약관 등): 표준 로고 줄을 넣음
 5) 첫 화면: 분야 표(hub_map)·짧은 이름(hub_lab)·남길 묶음(hub_keep: 돈 계산 28가지, 새로 나온 것, 전체 목록, 적용 세율)·옛 #주소 이동"""
import html, json, os, re
from urllib.parse import urljoin

BRAND = ('<div class="brand"><div class="in"><a class="logo" href="/ko/">홍라이프 계산기</a></div></div>\n')
TAG = r'<(/?)%s\b[^>]*>'


def bal(s, i, tag):
    """s[i:] 가 <tag …> 로 시작할 때 짝이 맞는 </tag> 뒤 위치"""
    d = 0
    for m in re.finditer(TAG % tag, s[i:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            return i + m.end()
    return -1


def txt(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def cut_el(s, rx):
    """rx 로 시작 태그를 찾아 그 요소 전체를 떼어 (떼고 남은 글, 요소) 로"""
    m = re.search(rx, s)
    if not m:
        return s, ''
    j = bal(s, m.start(), re.match(r'<(\w+)', m.group(0)).group(1))
    return (s, '') if j < 0 else (s[:m.start()] + s[j:], s[m.start():j])


# ------------------------------------------------------------------ 쪽마다
def norm_brand(h, url):
    """로고 줄이 없는 쪽"""
    if re.search(r'<div class="brand(?:bar)?"[^>]*><div class="in">', h):
        # 크리스마스 쪽: <div class="brandbar" style="…"> → 엔진이 찾는 모양으로
        return re.sub(r'<div class="(brand(?:bar)?)" style="[^"]*"><div class="in">', r'<div class="\1"><div class="in">', h, count=1)
    b = h.find('<body')
    b = h.find('>', b) + 1
    s = h[b:]
    m = re.match(r'\s*<header class="top"><a class="home".*?</header>', s, re.S)
    if m:  # 시계·채점: 사이트 머리글 → 로고 줄, 눈썹 글·h1·설명 → header.hero
        s = s[m.end():]
        k = re.search(r'<span class="eyebrow">(.*?)</span>\s*(<h1.*?</h1>)\s*(<p class="sub">.*?</p>)', s, re.S)
        if k:
            s = '<header class="hero">%s%s</header>\n' % (k.group(2), k.group(3)) + s[:k.start()] + s[k.end():]  # <main> 앞으로 (안에 두면 계산기 카드가 main 과 엇갈림)
        return h[:b] + BRAND + s
    m = re.match(r'\s*<header class="top"><div class="in"><div class="row"><a class="logo".*?</a></div><span class="kick">.*?</span>', s, re.S)
    if m:  # 가계부
        return h[:b] + BRAND + '<header class="hero"><div class="in">' + s[m.end():]
    s = re.sub(r'<header class="bar">.*?</header>', '', s, count=1, flags=re.S)  # 쇼츠 메이커
    s = re.sub(r'<p(?: class="top")?><a href="(?:/ko/|\./)">← [^<]*</a></p>', '', s, count=1)  # 소개·약관 '← 계산기로 돌아가기' (새 머리글에 로고·홈이 있음)
    return h[:b] + BRAND + s


def norm_hero(h):
    m = re.search(r'<div class="hero">', h)
    if m and not re.search(r'<header class="(?:hero|top)"', h):
        j = bal(h, m.start(), 'div')
        if j > 0:
            h = h[:m.start()] + '<header class="hero">' + h[m.end():j - 6] + '</header>' + h[j:]
    m = re.search(r'<header class="(?:hero|top)"[^>]*>(.*?)</header>', h, re.S)
    if not m or '<h1' not in m.group(1):
        return h
    x = m.group(1)
    h1 = re.search(r'<h1.*?</h1>', x, re.S).group(0)
    rest = x.replace(h1, '', 1)
    lead = ''
    for rx in (r'<p class="(?:sub|lead|deck)"[^>]*>.*?</p>', r'<p>.*?</p>'):
        k = re.search(rx, rest, re.S)
        if k:
            lead = k.group(0)
            rest = rest.replace(lead, '', 1)
            break
    rest = re.sub(r'<div(?: class="(?:in|row)")?>', '', rest)  # 틀만 있는 div 는 풀고 글 요소만 봄
    keep = []
    for k in re.finditer(r'<(span|p|div|a)\b([^>]*)>(?!\s*<(?:div|p|h1)\b)(.*?)</\1>', rest, re.S):
        if 'class="year"' in k.group(2) or 'class="crumb"' in k.group(2) or not txt(k.group(3)):
            continue
        a = re.sub(r'\s*class="[^"]*"', '', k.group(2)) if k.group(1) != 'a' else k.group(2)
        keep.append('<%s%s>%s</%s>' % ('a' if k.group(1) == 'a' else 'span', a, k.group(3).strip(), 'a' if k.group(1) == 'a' else 'span'))
    bm = re.search(r'<div class="brand(?:bar)?"><div class="in">.*?<span class="meta">(.*?)</span></div></div>', h, re.S)
    if bm and '<a' not in bm.group(1) and '기준' in bm.group(1) and not keep:
        keep.append('<span>%s</span>' % bm.group(1).strip())
    asof = '<div class="rd-asof">%s</div>' % ''.join(keep) if keep else ''
    return h[:m.start()] + '<header class="hero">' + h1 + lead + '</header>' + asof + h[m.end():]


def norm_footer(h):
    m = None
    for m in re.finditer(r'<footer\b[^>]*>', h):
        pass
    if not m:
        # 꼬리말이 없는 소개·약관 쪽: 엔진이 </main> 뒤에서 나누게 빈 자리만 — 넣지 않음(엔진이 첫 script 로 나눔)
        return h
    j = h.find('</footer>', m.start()) + 9
    f = h[m.start():j]
    rest = h[:m.start()] + h[j:]
    w = re.search(r'<(div|main) class="wrap"[^>]*>', rest)
    if not w or w.start() > m.start():
        return h
    e = bal(rest, w.start(), w.group(1))
    if e < 0 or e < m.start():  # 꼬리말이 이미 .wrap 밖
        return h
    return rest[:e] + '\n' + f + rest[e:]


def norm_index(h):
    m = re.search(r'<nav class="calc-index"[^>]*>', h)
    if not m:
        return h
    j = h.find('</nav>', m.start()) + 6
    return h[:m.start()] + '<details class="rd-ci"><summary>전체 계산기 목록 보기</summary>' + h[m.start():j] + '</details>' + h[j:]


def norm_page(fp, url, plain):
    h0 = h = open(fp, encoding='utf-8', errors='ignore').read()
    if 'http-equiv="refresh"' in h or '<body' not in h or 'data-rd-cc=' in h:
        return False
    h = norm_brand(h, url)
    if not plain:
        h = norm_hero(h)
    h = norm_footer(h)
    h = norm_index(h)
    if h != h0:
        open(fp, 'w', encoding='utf-8').write(h)
        return True
    return False


# ------------------------------------------------------------------ 첫 화면
FAM = {'정부 지원금': 'benefits', '대출·투자·은퇴': 'money', '사업·부업': 'biz', 'AI·회사': 'ai', '집·생활': 'tools', '건강·피트니스': 'health',
       '수학·통계': 'math', '과학·공학': 'sci', 'IT·개발': 'tech', '단위 변환·규격': 'conv', '스포츠·게임': 'games'}
GRID = {'주식·ETF': 'stock', '저축·연금': 'save', '부동산·대출': 'estate', '세금': 'tax', '직장인': 'gw', '출산·육아': 'baby', '자동차': 'car',
        '건강·운세': 'health', '수학·통계': 'math', '도구': 'tools'}


def absu(u):
    return re.sub(r'index\.html$', '', urljoin('/ko/', u))


def abs_links(s):
    return re.sub(r'href="(?!https?:|/|#|mailto:)([^"]*)"', lambda m: 'href="%s"' % urljoin('/ko/', m.group(1)), s)


def hub(fp, D):
    h = open(fp, encoding='utf-8').read()
    if 'data-rd-cc=' in h or '<nav class="calc-index"' not in h:
        return
    known = set(c['id'] for c in D['categories'])
    hm, hl = {}, {}
    # 탭 단추(28개)와 분야별 링크
    tabs = re.findall(r'<button role="tab"[^>]*data-tab="(\w+)"[^>]*data-group="(\w+)"[^>]*>(.*?)</button>', h)
    for t, g, n in tabs:
        hm.setdefault('/ko/%s.html' % t, g)
        hl.setdefault('/ko/%s.html' % t, txt(n))
    for a, n in re.findall(r'<a class="sublink"([^>]*)>(.*?)</a>', h, re.S):
        g = re.search(r'data-group="(\w+)"', a).group(1)
        u = absu(re.search(r'href="([^"]+)"', a).group(1))
        if '전체 보기' in n:
            continue
        if g in known:
            hm.setdefault(u, g)
        hl.setdefault(u, txt(n))
    ci = h[h.index('<nav class="calc-index"'):]
    ci = ci[:ci.index('</nav>') + 6]
    for name, ul in re.findall(r'<b>([^<]+)</b>(?:<span>[^<]*</span></summary>)?\s*<ul>(.*?)</ul>', ci, re.S):
        g = GRID.get(name) or FAM.get(name)
        for u, n in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', ul, re.S):
            if '전체 보기' in n:
                continue
            if g:
                hm.setdefault(absu(u), g)
            hl.setdefault(absu(u), txt(n))
    D['hub_map_extra'], D['hub_lab_extra'] = hm, hl
    D['popular'] = D.get('popular') or [absu(u) for u in re.findall(r'<a href="([^"]+)"><em>\d', h)]
    # --- 돈 계산 28가지: 첫 화면 한 화면 안에 있던 계산기의 제목·한 줄 설명 → 각자 쪽으로 가는 목록
    items = []
    for t, g, n in tabs:
        m = re.search(r'<section class="panel" id="p-%s"[^>]*>.*?<h2>(.*?)</h2>\s*<p class="lead">(.*?)</p>' % t, h, re.S)
        if m and os.path.exists(os.path.join(os.path.dirname(fp), t + '.html')):
            items.append('<li><a href="/ko/%s.html"><b>%s</b><span>%s</span></a></li>' % (t, m.group(1), txt(m.group(2)) and html.escape(txt(m.group(2)))))
    K = D['prep_text']
    keep = ['<section class="rd-msec rd-kmoney" id="money-tools"><h2>%s</h2><p class="sd">%s</p><ul>%s</ul></section>' % (K['money_h'], K['money_sd'], ''.join(items))]
    # --- 새로 나온 계산기(움직이는 배너의 글·링크) → 가만히 있는 목록
    sl = []
    for s in re.findall(r'<div class="fs[^"]*"[^>]*>(.*?)<div class="vis"', h, re.S):
        k = re.search(r'<span class="k">(.*?)</span>', s, re.S)
        t = re.search(r'<h2>(.*?)</h2>', s, re.S)
        p = re.search(r'<p>(.*?)</p>', s, re.S)
        ls = re.findall(r'<a class="(cta2?)" href="([^"]+)">(.*?)</a>', s, re.S)
        if not (t and p and ls):
            continue
        sl.append('<li><small>%s</small><h3>%s</h3><p>%s</p><div>%s</div></li>' % (
            k.group(1) if k else '', re.sub(r'<br\s*/?>', ' ', t.group(1)), p.group(1),
            ''.join('<a href="%s">%s</a>' % (urljoin('/ko/', u), n) for _, u, n in ls)))
    if sl:
        keep.append('<section class="rd-msec rd-knew"><h2>%s</h2><p class="sd">%s</p><ul>%s</ul></section>' % (K['new_h'], K['new_sd'], ''.join(sl)))
    # --- 전체 목록 + 찾기 스크립트
    ci = ci.replace("계산기 찾기 (예: 퇴직금, BMI)", "예: 퇴직금, BMI")  # 휴대폰에서 안내 글자가 잘리던 것
    q = re.search(r'<script>\(function\(\)\{var q=document\.getElementById\("ci-q"\).*?</script>', h, re.S)
    keep.append('<section class="rd-msec rd-kall">%s</section>%s' % (abs_links(ci), q.group(0) if q else ''))
    # --- 적용한 세율·기준 (꼬리말에 탭마다 나오던 글) → 접고 펴는 칸, 꼬리말은 짧게
    fm = re.search(r'<footer>(.*?)</footer>', h, re.S)
    foot = fm.group(1)
    bank = re.search(r'bank:\s*\{\s*asof:\s*"([^"]*)",\s*fixLow:\s*([\d.]+),\s*fixHigh:\s*([\d.]+),\s*varLow:\s*([\d.]+),\s*varHigh:\s*([\d.]+),\s*src:\s*"([^"]*)"', h)
    notes = []
    for f, x in re.findall(r'<div data-for="([^"]*)">(.*?)</div>', foot, re.S):
        if f == 'apt':
            continue  # 청약 일정 화면은 이미 꺼져 있음
        if bank:
            a, fl, fh, vl, vh, src = bank.groups()
            x = x.replace('<span id="cfg-bankfoot">-</span>', '5대 은행 %s 기준 고정형 연 %.2f~%.2f%%, 변동형 연 %.2f~%.2f%%(%s)' % (a, float(fl), float(fh), float(vl), float(vh), src))
        notes.append('<li>%s</li>' % x.strip())
    st = re.search(r'<span class="stamp"[^>]*>(.*?)</span>', h, re.S)
    keep.append('<section class="rd-msec rd-kbase"><h2>%s</h2><p class="sd">%s</p><details class="rd-ci"><summary>%s</summary><ul>%s</ul></details></section>'
                % (K['base_h'], st.group(1) if st else '', K['base_open'], ''.join(notes)))
    D['hub_keep'] = ''.join(keep)
    foot2 = re.sub(r'\s*<div data-for="[^"]*">.*?</div>', '', foot, flags=re.S)
    h = h[:fm.start()] + '<footer>' + abs_links(foot2) + '</footer>' + h[fm.end():]
    # --- 옛 주소 /ko/#sell, /ko/#c-car → 그 계산기·분야 쪽으로
    cats = {c['id']: '/ko/%s/%s.html' % (D.get('cat_dir', 'categoria'), c['slug']) for c in D['categories']}
    cats.update({'look': '/ko/#calc-index', 'qa': '/ko/qa/', 'labor': cats.get('gw', '/ko/')})
    D['hub_hash'] = ('<script>(function(){var T=%s,C=%s;function go(){var h=location.hash.slice(1),m=h.match(/^c-([a-z]+)$/);'
                     'if(T.indexOf(h)>=0)location.replace("/ko/"+h+".html");else if(h==="apt")location.replace(C.estate);else if(m&&C[m[1]])location.replace(C[m[1]])}'
                     'go();window.addEventListener("hashchange",go)})()</script>') % (
        json.dumps([t for t, _, _ in tabs]), json.dumps(cats, ensure_ascii=False))
    open(fp, 'w', encoding='utf-8').write(h)


def prep(root, D):
    from rdlib import is_plain
    base = os.path.join(root, 'ko')
    n = 0
    for d, _, fs in os.walk(base):
        for f in fs:
            if not f.endswith('.html'):
                continue
            fp = os.path.join(d, f)
            url = '/' + re.sub(r'index\.html$', '', os.path.relpath(fp, root).replace(os.sep, '/'))
            if url == '/ko/' or url in D.get('exclude', ()):
                continue
            n += norm_page(fp, url, is_plain(D, url))
    hub(os.path.join(base, 'index.html'), D)
    # 사이드바 '오늘의 계산': 가장 새 글 6개 (날마다 새 글이 생기므로 배포 때 읽음)
    ti = os.path.join(base, 'today', 'index.html')
    if not D.get('news') and os.path.exists(ti):
        got = []
        for u, t in re.findall(r'<a [^>]*href="([^"]*\d{4}-\d\d-\d\d-[^"]+\.html)"[^>]*>(.*?)</a>', open(ti, encoding='utf-8').read(), re.S):
            u = urljoin('/ko/today/', u)
            m = re.search(r'\d{4}-(\d\d)-(\d\d)', u)
            if txt(t) and u not in [g['u'] for g in got]:
                got.append({'t': txt(t), 'u': u, 'd': '%d월 %d일' % (int(m.group(1)), int(m.group(2)))})
        D['news'] = got[:6]
    print('prep_ko: 맞춘 쪽', n, '분야 표', len(D.get('hub_map_extra', {})))


