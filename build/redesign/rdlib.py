"""새 디자인 엔진 공용 부품 (2026-12-23).
나라 데이터 파일(build/redesign/data/<cc>.json)이 있는 나라만 바꾼다. 화면 글자는 모두 데이터 파일에서 온다.
- 머리글(☰ Todas · 로고 · 나라 · 검색) + 분야 줄(나라 전용 분야 + Mais ▾)
- 사이드바(방문자 → 접는 바로가기 3개 → 12칸 → 인기/최근 → 날짜·공지)
- 카드, 저장·공유, 새 페이지용 <head>
"""
import html, json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_BUILD = os.path.dirname(HERE)
SITE = 'https://honglifecalc.com'
LATE = ('ko', 'en', 'hi')  # 남의 카드 그림을 다시 쓰는 나라: 그림 설명 글이 서로 섞이지 않게
ASSET_V = '20261227b'  # 시험지 PDF 출처 줄(rd-exam.js·css, 2026-12-25) / 이전: 최종 검토 13: at·ae·ph 묶음 (rd.js 오스트리아 숫자·필리핀 바이버 단추, rd-exam.js 글쓰기 칸 줄 수) (2026-12-24)


def esc(s):
    return html.escape(str(s if s is not None else ''), quote=True)


def strip_tags(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def slugify(s):
    import unicodedata
    s = unicodedata.normalize('NFD', str(s)).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def countries():
    d = os.path.join(HERE, 'data')
    out = []
    for f in sorted(os.listdir(d)):
        if f.endswith('.json') and not f.startswith('_'):
            out.append(f[:-5])
    return out


def load(cc):
    D = json.load(open(os.path.join(HERE, 'data', cc + '.json'), encoding='utf-8'))
    D['catmap'] = {c['id']: c for c in D['categories']}
    # home = 나라 첫 화면 주소. 미국은 / (patch_root_us.py 가 /us/ 를 / 로 옮김) — 데이터 파일 "home" 으로 바꿈
    D['home'] = D.get('home') or '/%s/' % cc
    imgs = {}
    p = os.path.join(HERE, 'card_images.json')
    if os.path.exists(p):
        try:
            imgs = json.load(open(p, encoding='utf-8'))
        except Exception:
            imgs = {}
    D['card_images'] = imgs
    # 카드 그림 설명 글(card_alt.json, 열쇠는 card_images.json 과 같음) → 그림 주소로 찾기. 없으면 alt="" (2026-12-23)
    alts = {}
    pa = os.path.join(HERE, 'card_alt.json')
    if os.path.exists(pa):
        try:
            alts = json.load(open(pa, encoding='utf-8'))
        except Exception:
            alts = {}
    # 뒤에 들어온 나라(LATE)가 다른 나라 그림을 같이 쓸 때: 먼저 있던 나라의 설명 글은 그대로, 그 나라 쪽에서는 자기 말 설명만 (2026-12-27)
    late = tuple('/%s/' % c for c in LATE)
    if cc in LATE:
        D['card_alt_img'] = {v: alts[k] for k, v in imgs.items() if alts.get(k) and k.startswith('/%s/' % cc)}
    else:
        D['card_alt_img'] = {v: alts[k] for k, v in imgs.items() if alts.get(k) and not k.startswith(late)}
        for k, v in imgs.items():
            if alts.get(k) and k.startswith(late):
                D['card_alt_img'].setdefault(v, alts[k])
    D['img_shown'] = []  # (페이지 주소, 그 페이지 자기 카드 그림) — 그림 사이트맵용
    return D


def img_alt(D, img):
    return D.get('card_alt_img', {}).get(img, '')


def cat_url(D, cid):
    return '/%s/%s/%s.html' % (D['cc'], D.get('cat_dir', 'categoria'), D['catmap'][cid]['slug'])


def T(D, k, **kw):
    s = D['s'].get(k, k)
    for a, b in kw.items():
        s = s.replace('{%s}' % a, str(b))
    return s


def X(D, k, **kw):
    s = D['exam'].get(k, k)
    if isinstance(s, str):
        for a, b in kw.items():
            s = s.replace('{%s}' % a, str(b))
    return s


def icon(cid_or_file, D=None):
    f = cid_or_file
    if D and cid_or_file in D['catmap']:
        f = D['catmap'][cid_or_file]['icon']
    return '/assets/art/' + f


# ---------------------------------------------------------------- page index
def _first(rx, h, flags=re.S):
    m = re.search(rx, h, flags)
    return m.group(1) if m else ''


def page_info(path_rel, h):
    """path_rel = '/br/x.html'"""
    title = strip_tags(_first(r'<title>(.*?)</title>', h))
    desc = html.unescape(_first(r'<meta name="description" content="([^"]*)"', h))
    h1 = _first(r'<h1[^>]*>(.*?)</h1>', h)
    body = h[h.find('<body'):]
    hero = _first(r'<header class="(?:hero|top)"[^>]*>(.*?)</header>', body)
    hp = strip_tags(_first(r'<p[^>]*>(.*?)</p>', hero)) if hero else ''
    faqs = []
    for q in re.findall(r'<(?:h3|summary)[^>]*>(.*?)</(?:h3|summary)>', body, re.S):
        t = strip_tags(q)
        if t.endswith(('?', '？', '؟')) and 8 < len(t) < 110 and t not in faqs:  # '？' = 일본어 물음표 (jp 2026-12-23), '؟' = 아랍어 물음표 (ar 2026-12-23)
            faqs.append(t)
    noindex = bool(re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', h[:20000], re.I))
    refresh = bool(re.search(r'http-equiv=["\']refresh', h[:20000], re.I))
    labels = []
    for m in re.finditer(r'<label[^>]*>(.*?)</label>', body, re.S):
        sp = _first(r'<span[^>]*>(.*?)</span>', m.group(1)) or m.group(1)
        t = strip_tags(re.sub(r'<(select|input|option|div)[^>]*>.*?(</\1>)?', ' ', sp, flags=re.S))
        t = re.sub(r'\s*\(.*$', '', t).strip(' :')
        if 2 < len(t) < 40 and t not in labels:
            labels.append(t)
    return {'url': path_rel, 'title': title, 'desc': desc, 'h1': strip_tags(h1), 'h1_html': h1.strip(),
            'compact': 'name="hl-compact"' in h[:20000], 'hp': hp, 'faqs': faqs, 'noindex': noindex or refresh, 'stub': not h1, 'labels': labels[:4]}


def short_name(t):
    t = re.split(r'\s+[–—]\s+|\s*\|\s*', t)[0]
    t = re.sub(r'\s*\((?:[^)]{12,})\)\s*$', '', t).strip()
    t = re.sub(r'^Calculadora (de |do |da |dos |das |para )?', '', t, flags=re.I)
    t = t[:1].upper() + t[1:]
    return t.strip()


def is_plain(D, url):
    """글·안내·목록 쪽: 계산기 카드 없이 원래 내용 그대로 새 머리글·사이드바만 (데이터 파일 "plain_rx": [정규식], ko 2026-12-27)"""
    return any(re.search(rx, url) for rx in D.get('plain_rx', ()))


CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'


def letter_of(D, name):
    """이름 첫 글자. 데이터 파일 "letters": "ko" 이면 한글은 첫소리(ㄱㄴㄷ, 된소리는 예사소리로), 숫자는 0–9, 영문은 A–Z 하나로 (ko 2026-12-27)"""
    c = (name[:1] or '#').upper()
    if D.get('letters') == 'ko':
        if '가' <= c <= '힣':
            c = CHO[(ord(c) - 0xac00) // 588]
            return {'ㄲ': 'ㄱ', 'ㄸ': 'ㄷ', 'ㅃ': 'ㅂ', 'ㅆ': 'ㅅ', 'ㅉ': 'ㅈ'}.get(c, c)
        return '0–9' if c.isdigit() else 'A–Z' if 'A' <= c <= 'Z' else '#'
    return c


def classify(D, url, hub_map):
    if url in D.get('overrides', {}):
        return D['overrides'][url]
    if url in hub_map and hub_map[url] in D['catmap']:
        return hub_map[url]
    for rx, cid in D.get('rules_rx', []):  # 주소 정규식 → 분야: 날마다 새로 생기는 글(/ko/today/…)도 주제별로 (데이터 파일 "rules_rx", ko 2026-12-27)
        if re.search(rx, url):
            return cid
    for pre, cid in D.get('rules', []):
        if url.startswith(pre):
            return cid
    return 'tools'


def is_example(D, url):
    if url.endswith('/'):
        return False
    return any(url.startswith(p) for p in D.get('example_prefixes', []))


def sitemap_lastmod(root):
    lm = {}
    p = os.path.join(root, 'sitemap.xml')
    if os.path.exists(p):
        for u, d in re.findall(r'<loc>https://honglifecalc\.com([^<]*)</loc>\s*<lastmod>([^<]*)</lastmod>', open(p, encoding='utf-8').read()):
            lm[u] = d
    return lm


def hub_labels(hub_html):
    """existing hub: link label + group for each /cc/ link"""
    m, lab = {}, {}
    for s in re.finditer(r'<section class="hlu-p" id="hlu-p-([a-z]+)"(.*?)</section>', hub_html, re.S):
        for u, t in re.findall(r'<a href="(/[a-z]+/[^"]*)"[^>]*>([^<]*)</a>', s.group(2)):
            m.setdefault(u, s.group(1))
            lab.setdefault(u, html.unescape(t).strip())
    return m, lab


def index_pages(root, D, hub_html):
    cc = D['cc']
    base = os.path.join(root, cc)
    hub_map, hub_lab = hub_labels(hub_html)
    for k, v in (D.get('hub_map_extra') or {}).items():  # 앞 단계(prep)가 첫 화면에서 읽은 분야·이름 (ko 2026-12-27)
        hub_map.setdefault(k, v)
    for k, v in (D.get('hub_lab_extra') or {}).items():
        hub_lab.setdefault(k, v)
    lm = sitemap_lastmod(root)
    pages = {}
    for d, _, fs in os.walk(base):
        for f in fs:
            if not f.endswith('.html'):
                continue
            fp = os.path.join(d, f)
            rel = '/' + os.path.relpath(fp, root).replace(os.sep, '/')
            if rel.startswith('/%s/%s/' % (cc, D.get('cat_dir', 'categoria'))):
                continue
            url = rel[:-len('index.html')] if f == 'index.html' else rel
            if url == '/%s/' % cc or url in D.get('exclude', ()):  # exclude = 다른 나라 계산기(예: /es/ 안의 멕시코 LFT 계산기)는 분야에 안 넣음 (es 2026-12-23)
                continue
            h = open(fp, encoding='utf-8', errors='ignore').read()
            if '<body' not in h:
                continue
            info = page_info(url, h)
            if info['stub']:
                continue
            info['file'] = fp
            info['cat'] = classify(D, url, hub_map)
            info['example'] = is_example(D, url)
            info['label'] = hub_lab.get(url) or short_name(info['h1'] or info['title'])
            if D.get('label_inline_fix') and not hub_lab.get(url) and info['h1']:
                # 'Reisebudget-<b>Rechner</b>' 이 'Reisebudget- Rechner' 로 보이던 것: 글자 안 꾸밈 태그는 띄어쓰기 없이 지움 (데이터 파일 "label_inline_fix": true)
                info['label'] = short_name(strip_tags(re.sub(r'</?(?:b|strong|em|i|span|mark|small|u)\b[^>]*>', '', info['h1_html'])))
            if D.get('label_cjk_join'):
                # '年终奖 个税计算器' → '年终奖个税计算器': 한자 사이 띄어쓰기(제목 꾸밈 흔적)만 지움 (데이터 파일 "label_cjk_join", zh 2026-12-23)
                info['label'] = re.sub(r'(?<=[\u3400-\u9fff\uff08\uff09])\s+(?=[\u3400-\u9fff\uff08\uff09])', '', info['label'])
            for a_, b_ in D.get('label_sub', ()):  # 이름 다듬기 정규식 (데이터 파일 "label_sub", 예: 끝의 '계산기' 빼기, ko 2026-12-27)
                info['label'] = re.sub(a_, b_, info['label']).strip() or info['label']
            if url in D.get('label_names', {}):  # 첫 화면 링크 글자에 띄어쓰기·다른 말이 섞인 것을 짧은 이름으로 (데이터 파일 "label_names", zh 2026-12-23)
                info['label'] = D['label_names'][url]
            info['lastmod'] = lm.get(url, '')
            if D.get('lastmod_index') and url.endswith('/') and not info['lastmod']:  # 사이트맵이 '/x/index.html' 로 적는 나라 (ko 2026-12-27)
                info['lastmod'] = lm.get(url + 'index.html', '')
            info['plain'] = is_plain(D, url)
            info['nolist'] = any(re.search(rx, url) for rx in D.get('nolist_rx', ()))  # 약관·소개처럼 분야·인기·최근 목록에 안 넣을 쪽
            lid = _first(r'<header class="hero">.*?</h1><p class="sub" id="([\w-]+)">', h) if D.get('prep') else ''
            if lid:
                info['lead_id'] = lid  # 쪽 스크립트가 고쳐 쓰는 한 줄 설명(공무원 3쪽 #lede)
            info['exam_page'] = url.startswith('/%s/%s/' % (cc, D.get('exam_dir', 'provas')))
            pages[url] = info
    # popularity rank: popular.json hub list first, then sitemap order
    pop = []
    try:
        pj = json.load(open(os.path.join(ROOT_BUILD, 'popular.json'), encoding='utf-8'))
        pop = pj.get('hubs', {}).get(cc, [])
    except Exception:
        pass
    pop = D.get('popular') or pop
    order = list(pop) + [u for u in hub_map if u not in pop]
    for i, u in enumerate(order):
        if u in pages:
            pages[u]['rank'] = i
    for p in pages.values():
        p.setdefault('rank', 10000 + (0 if not p['example'] else 5000))
    return pages


def card_text(D, p):
    ov = D.get('cards', {}).get(p['url'], {})
    name = ov.get('name') or p['label']
    sub = ov.get('sub') or p.get('hp') or ''
    if not sub or sub.lower() == (p['desc'] or '').lower():
        sub = sub or T(D, 'sub_default')
    desc = ov.get('desc') or p['desc'] or p.get('hp') or ''
    uses = ov.get('uses') or [q for q in p.get('faqs', []) if len(q) < 70][:2]
    if len(uses) < 2:
        uses = (uses + D['s']['uses_default'])[:2]
    img = ov.get('img') or D['card_images'].get(p['url'])
    return name, sub, desc, uses, img


# ---------------------------------------------------------------- pieces
def header(D, active=None):
    cc = D['cc']
    bar = ''.join('<a href="%s" data-k="%s"%s>%s</a>' % (cat_url(D, c), c, ' class="on" aria-current="page"' if c == active else '',
                                                        esc(D['catmap'][c]['name'])) for c in D['bar'])
    more = ''.join('<a href="%s"><img src="%s" alt="" width="22" height="22" loading="lazy">%s</a>' % (
        cat_url(D, c), icon(c, D), esc(D['catmap'][c]['name'])) for c in D['g12'])
    allc = ''.join('<a href="%s"%s><img src="%s" alt="" width="28" height="28" loading="lazy"><span>%s</span></a>' % (
        cat_url(D, c['id']), ' class="on"' if c['id'] == active else '', icon(c['id'], D), esc(c['name'])) for c in D['categories'])
    return ('<div class="brand rd-hd"><div class="in">'
            '<button type="button" class="rd-allb" aria-expanded="false" aria-controls="rd-drawer">☰ %s</button>'
            '<a class="logo" href="%s"><img class="hl-mark" src="/assets/brand/symbol-small.svg" width="28" height="28" alt="">%s</a>'
            '<span class="flag">%s %s</span>'
            '<div class="hl-sb rd-sb" role="search" data-ph="%s"></div>'
            '</div>'
            '<nav class="rd-cbar" aria-label="%s"><div class="rd-cin">%s<button type="button" class="rd-more" aria-expanded="false">%s ▾</button></div>'
            '<button type="button" class="rd-ar rd-arl" aria-label="‹" hidden>‹</button><button type="button" class="rd-ar rd-arr" aria-label="›">›</button>'
            '<div class="rd-morep" hidden>%s</div></nav></div>'
            '<div class="rd-drawer" id="rd-drawer" hidden><div class="rd-dw"><div class="rd-dwh"><b>%s</b><button type="button" class="rd-dwx">%s</button></div>'
            '<div class="rd-dwg">%s</div></div></div>'
            ) % (esc(T(D, 'all')), D['home'], esc(D['site_name']), D['flag'], esc(D['country']), esc(T(D, 'search_ph')), esc(T(D, 'all_title')), bar,
                 esc(T(D, 'more')), more, esc(T(D, 'all_title')), esc(T(D, 'close')), allc)


def share_block(D, lead=True):
    names = D['s']['share_names']
    msg = {'instagram': T(D, 'insta_tip'), 'copy': T(D, 'copied'), 'wechat': T(D, 'wechat_tip')}  # wechat = 이 페이지 QR 창 안내 (zh 2026-12-23)
    btns = ''.join('<button type="button" data-sh="%s"%s>%s</button>' % (k, (' data-msg="%s"' % esc(msg[k])) if k in msg else '', esc(names[k])) for k in D['share'])
    return ('<section class="rd-sec rd-share-sec"><h2>%s</h2><div class="rd-card">%s<div class="rd-share" data-text="%s">%s</div></div></section>'
            % (esc(T(D, 'sec_share')), ('<p class="rd-mut">%s</p>' % esc(T(D, 'share_lead'))) if lead else '',
               esc(T(D, 'share_text')), btns))


def card(D, p, top=False, lite=False):
    name, sub, desc, uses, img = card_text(D, p)
    cat = D['catmap'][p['cat']]
    if lite:
        # 계산기가 수백 개인 분야: 카드 글을 짧게 해서 쪽 크기를 줄임 (데이터 파일 "lite_over", ko 2026-12-27)
        d_ = desc if len(desc) <= 64 else desc[:62].rstrip() + '…'
        return ('<a class="rd-kc rd-lite" href="%s" data-n="%s" data-l="%s" data-ex="%d" data-r="%d" data-d="%s">%s<b class="nm">%s</b><span class="ds">%s</span></a>') % (
            esc(p['url']), esc(name.lower()), esc(letter_of(D, strip_tags(name))), 1 if p.get('example') else 0, p.get('rank', 99999), esc(p.get('lastmod', '')),
            '<img src="%s" alt="" loading="lazy" decoding="async"%s>' % ((esc(img), '') if img else (icon(cat['id'], D), ' class="ic"')), esc(name), esc(d_))
    chips = ''.join('<span class="%s">%s</span>' % ('f' if i == 0 else '', esc(c)) for i, c in enumerate(D['s']['chips_card']))
    if top:
        chips += '<span class="h">%s</span>' % esc(T(D, 'chip_top'))
    vis = ('<div class="rd-kimg"><img src="%s" alt="%s" loading="lazy" decoding="async"></div>' % (esc(img), esc(img_alt(D, img)))) if img else \
          ('<div class="rd-lg"><img src="%s" alt="" width="38" height="38" loading="lazy"></div>' % icon(cat['id'], D))
    letter = letter_of(D, strip_tags(name))
    return ('<a class="rd-kc%s" href="%s" data-n="%s" data-l="%s" data-ex="%d" data-r="%d" data-d="%s">%s'
            '<b class="nm">%s</b><span class="sb">%s</span><span class="ds">%s</span>'
            '<span class="us"><span>%s</span><span>%s</span></span><span class="bdg">%s</span>'
            '<span class="ft"><span class="ct">%s</span><span class="go2">%s</span></span></a>'
            ) % (' has-img' if img else '', esc(p['url']), esc(name.lower()), esc(letter), 1 if p.get('example') else 0,
                 p.get('rank', 99999), esc(p.get('lastmod', '')), vis, esc(name), esc(sub), esc(desc), esc(uses[0]), esc(uses[1]),
                 chips, esc(cat['name']), esc(T(D, 'use_now')))


def g12(D, pages_by_cat):
    out = []
    for c in D['g12']:
        n = len(pages_by_cat.get(c, []))
        out.append('<a href="%s"><img src="%s" alt="" width="46" height="46" loading="lazy"><span>%s</span><small>%s</small></a>' % (
            cat_url(D, c), icon(c, D), esc(D['catmap'][c]['name']), n if n else esc(T(D, 'en_lbl'))))
    out.append('<a href="/%s/%s"><img src="/assets/art/ic-look.svg" alt="" width="46" height="46" loading="lazy"><span>%s</span><small>%s</small></a>' % (
        D['cc'], D.get('notices_slug', 'avisos.html'), esc(T(D, 'g12_notice')), esc(T(D, 'g12_notice_s'))))
    out.append('<a href="/%s/%s"><img src="/assets/art/ic-qa.svg" alt="" width="46" height="46" loading="lazy"><span>%s</span><small>%s</small></a>' % (
        D['cc'], D.get('faq_slug', 'duvidas.html'), esc(T(D, 'g12_faq')), esc(T(D, 'g12_faq_s'))))
    out.append('<a href="%s"><img src="/assets/art/ic-tools.svg" alt="" width="46" height="46" loading="lazy"><span>%s</span><small>%s</small></a>' % (
        esc(T(D, 'req_url')), esc(T(D, 'g12_req')), esc(T(D, 'g12_req_s'))))
    return '<div class="rd-g12">%s</div>' % ''.join(out)


def folds(D, active):
    fl = (D['catmap'].get(active) or {}).get('folds') or D.get('folds_default') or []
    out = []
    for i, (t, links) in enumerate(fl[:3]):
        li = ''.join('<a href="%s" target="_blank" rel="noopener">%s ↗</a>' % (esc(u), esc(n)) for n, u in links)
        out.append('<details class="rd-fold"><summary><span>%s</span><i>+</i></summary><div>%s</div></details>' % (esc(t), li))
    return '<div class="rd-folds">%s</div>' % ''.join(out)


def visitors(D):
    if not D.get('visitors_api'):
        return ''
    v = D['s']['vis']
    return ('<div class="rd-vis" data-api="%s" hidden><div><small>%s</small><b data-v="now">-</b></div><div><small>%s</small><b data-v="today">-</b></div>'
            '<div><small>%s</small><b data-v="yday">-</b></div></div>') % (esc(D['visitors_api']), esc(v[0]), esc(v[1]), esc(v[2]))


def fmt_d(d, D=None):
    try:
        y, m, dd = d.split('-')
        if D and D.get('date_iso'):  # 스웨덴 2026-12-23 (데이터 파일 "date_iso": true, se 2026-12-24)
            return d
        if D and D.get('date_order') == 'md':  # 미국식 월/일
            return '%s/%s' % (m, dd)
        if D and D.get('date_fmt'):  # 중국 12月23日 (데이터 파일 "date_fmt": "{m}月{d}日", zh 2026-12-23)
            return D['date_fmt'].replace('{mon}', D['months'][int(m) - 1] if D.get('months') else m).replace('{dd}', dd).replace('{mm}', m).replace('{m}', str(int(m))).replace('{d}', str(int(dd))).replace('{y}', y)  # {dd}.{mm}.{y} = 24.12.2026 (ch 2026-12-24), {dd}.{mm} = 05.01 (tr 2026-12-23), {mon} {d} = Dec 24 (데이터 파일 "months", ca 2026-12-24)
        if D and D.get('date_sep'):  # 독일 23.12.
            return '%s%s%s%s' % (dd, D['date_sep'], m, D['date_sep'])
        return '%s/%s' % (dd, m)
    except Exception:
        return d


def sidebar(D, ctx, active=None, exam=False, near=None):
    """ctx: dict with pop, new (lists of pages), by_cat, dates, notices, exam_side"""
    parts = [visitors(D)]
    if near:  # 같은 분야 계산기를 맨 위로 (2026-12-27)
        sib = [q for q in sorted(ctx['by_cat'].get(active, []), key=lambda x: (x['noindex'], x['example'], x['rank'])) if q['url'] != near['url']][:10]
        parts.append('<div class="rd-card rd-near"><h3>%s</h3>%s</div>' % (esc(D['catmap'][active]['name']), ''.join('<a href="%s">%s</a>' % (esc(q['url']), esc(q['label'])) for q in sib)))
    if exam:
        parts.append(ctx.get('exam_side', ''))
    else:
        parts.append(folds(D, active))
    parts.append(g12(D, ctx['by_cat']))
    if not exam:
        pop = ''.join('<div class="rd-li"><a href="%s">%s</a></div>' % (esc(p['url']), esc(p['label'])) for p in ctx['pop'][:6])
        new = ''.join('<div class="rd-li"><a href="%s">%s</a><span>%s</span></div>' % (esc(p['url']), esc(p['label']), fmt_d(p['lastmod'], D)) for p in ctx['new'][:6])
        parts.append('<div class="rd-card rd-tabs" data-tabs><div class="rd-tb"><button type="button" class="on" data-t="0">%s</button><button type="button" data-t="1">%s</button></div>'
                     '<div data-p="0">%s</div><div data-p="1" hidden>%s</div></div>' % (esc(T(D, 'pop_tab')), esc(T(D, 'new_tab')), pop, new))
    tabs, panes = [], []
    nt = D['s']['news_tabs']
    for key, items in (('news', ctx.get('news', [])), ('dates', ctx.get('dates', [])), ('notices', ctx.get('notices', []))):
        if not items:
            continue
        i = len(tabs)
        tabs.append('<button type="button" data-t="%d"%s>%s</button>' % (i, ' class="on"' if i == 0 else '', esc(nt[key])))
        panes.append('<div data-p="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', ''.join(
            '<div class="rd-li"><a href="%s">%s</a><span>%s</span></div>' % (esc(u), esc(t), esc(d)) for t, u, d in items[:6])))
    if tabs:
        parts.append('<div class="rd-card rd-tabs" data-tabs><div class="rd-tb">%s</div>%s<a class="rd-moreln" href="/%s/%s">%s</a></div>'
                     % (''.join(tabs), ''.join(panes), D['cc'], D.get('notices_slug', 'avisos.html'), esc(T(D, 'see_all'))))
    return '<aside class="rd-side%s">%s</aside>' % (' rd-xside' if exam else '', ''.join(parts))


def assets_head(D):
    if D.get('css_extra'):  # 그 나라에만 붙는 모양 파일·파일 버전 (데이터 파일 "css_extra", "asset_v", ko 2026-12-27)
        v = D.get('asset_v') or ASSET_V
        return ('<link rel="stylesheet" href="/assets/rd/rd.css?v=%s" id="rd-css"><link rel="stylesheet" href="/assets/rd/%s?v=%s">'
                '<script src="/assets/rd/rd.js?v=%s" defer></script>') % (v, D['css_extra'], v, v)
    return ('<link rel="stylesheet" href="/assets/rd/rd.css?v=%s" id="rd-css">'
            '<script src="/assets/rd/rd.js?v=%s" defer></script>') % (ASSET_V, ASSET_V)


def new_head(D, tpl_head, title, desc, url, ld=None, noindex=False, manifest=None, og_img=None):
    """tpl_head: analytics block copied from the country hub (between <head> and <meta charset>)"""
    ld = ld or []
    can = SITE + url
    # 오른쪽에서 왼쪽으로 쓰는 나라(사우디 /ar/ — 데이터 파일 "dir": "rtl")는 새 쪽에도 dir="rtl" (ar 2026-12-23)
    h = ['<!doctype html>\n<html lang="%s"%s>\n<head>' % (D['lang'], ' dir="rtl"' if D.get('dir') == 'rtl' else ''), tpl_head,
         '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="only light">',
         '<title>%s</title>' % esc(title), '<meta name="description" content="%s">' % esc(desc)]
    if noindex:
        h.append('<meta name="robots" content="noindex,follow">')
    h.append('<link rel="canonical" href="%s">' % can)
    h.append('<link rel="alternate" hreflang="%s" href="%s">' % (D['lang'], can))
    h.append('<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">'
             % (esc(title), esc(desc), can))
    og = og_img or ('%s/assets/og/%s.png' % (SITE, D['cc']))
    h.append('<meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">' % esc(og))
    h.append('<meta name="theme-color" content="#4f46e5">')
    h.append('<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">')
    if manifest:
        h.append('<link rel="manifest" href="%s">' % manifest)
    h.append('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">')
    if D.get('font_css'):  # 나라 글꼴(아랍어 Noto Sans Arabic 등) — 기존 나라 쪽이 쓰던 글꼴을 새 쪽에도 (데이터 파일 "font_css", ar 2026-12-23)
        h.append('<link rel="stylesheet" href="%s">' % esc(D['font_css']))
    for x in ld:
        h.append('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False).replace('</', '<\\/'))
    h.append(D.get('new_scripts') or '<script src="/assets/app.js" defer></script><script src="/assets/hl-extras-g.js" defer></script>')
    h.append(assets_head(D))
    h.append('</head>')
    return '\n'.join(h)


def crumb_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}


def page(D, head, main_html, side_html, active, footer, body_attr='', extra_end=''):
    return ('%s\n<body class="rd"%s data-rd-cc="%s">\n%s\n<div class="rd-page"><main class="rd-main" id="rd-main">%s</main>%s</div>\n%s\n%s</body>\n</html>\n'
            % (head, body_attr, D['cc'], header(D, active), main_html, side_html, footer, extra_end))


def manifest_path(D, cid):
    return '/app/m/%s-cat-%s.webmanifest' % (D['cc'], D['catmap'][cid]['slug'])


def write_manifests(root, D, by_cat):
    os.makedirs(os.path.join(root, 'app', 'm'), exist_ok=True)
    for c in D['categories']:
        cid = c['id']
        url = cat_url(D, cid)
        sc = [{'name': p['label'][:40], 'short_name': p['label'][:24], 'url': p['url'] + '?source=pwa',
               'icons': [{'src': '/assets/rd/app/%s-192.png' % cid, 'sizes': '192x192', 'type': 'image/png'}]}
              for p in sorted(by_cat.get(cid, []), key=lambda x: x['rank'])[:4]]
        m = {'id': url, 'name': '%s · %s' % (c['name'], D['site_name']), 'short_name': c['name'][:24],
             'description': c['desc'], 'lang': D['lang'], 'dir': D.get('dir', 'ltr'), 'start_url': url + '?source=pwa', 'scope': '/',
             'display': 'standalone', 'theme_color': '#4f46e5', 'background_color': '#f8fafc',
             'icons': [{'src': '/assets/rd/app/%s-192.png' % cid, 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
                       {'src': '/assets/rd/app/%s-512.png' % cid, 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                       {'src': '/assets/icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
             'shortcuts': sc}
        with open(os.path.join(root, manifest_path(D, cid).lstrip('/')), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False)


def add_image_sitemap(root, D):
    """자기 카드 그림을 보여 주는 페이지(계산기 도구 카드·시험 페이지)를 sitemap-images.xml 에 넣음. 있는 항목은 그대로 두고 그림만 덧붙임 (2026-12-23)"""
    p = os.path.join(root, 'sitemap-images.xml')
    if not os.path.exists(p) or not D.get('img_shown'):
        return 0
    s = open(p, encoding='utf-8').read()
    # 사이트맵(sitemap.xml)에 없는 페이지(sitemap_exclude.txt·재공개 대기 등)는 그림 사이트맵에도 넣지 않음. '/x/' 는 사이트맵 표기('/x/index.html')로 (검토 2026-12-23)
    sp = os.path.join(root, 'sitemap.xml')
    sm = open(sp, encoding='utf-8').read() if os.path.exists(sp) else ''
    n = 0
    for url, img in D['img_shown']:
        if url.endswith('/') and '<loc>%s%s</loc>' % (SITE, url) not in sm:
            url += 'index.html'
        if '<loc>%s%s</loc>' % (SITE, url) not in sm:
            continue
        loc = '<loc>%s%s</loc>' % (SITE, url)
        il = '<image:loc>%s%s</image:loc>' % (SITE, esc(img))
        alt = img_alt(D, img)
        cap = ('<image:caption>%s</image:caption><image:title>%s</image:title>' % (esc(alt), esc(alt))) if alt else ''
        blk = '<image:image>%s%s</image:image>' % (il, cap)
        if loc in s:
            i = s.index(loc)
            j = s.index('</url>', i)
            if il in s[i:j]:
                continue
            s = s[:j] + blk + s[j:]
        else:
            s = s.replace('</urlset>', '  <url>%s%s</url>\n</urlset>' % (loc, blk))
        n += 1
    if n:
        open(p, 'w', encoding='utf-8').write(s)
    return n


def add_sitemap(root, urls):
    p = os.path.join(root, 'sitemap.xml')
    if not os.path.exists(p):
        return 0
    s = open(p, encoding='utf-8').read()
    today = datetime.date.today().isoformat()
    add = ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, u, today) for u in urls if '<loc>%s%s</loc>' % (SITE, u) not in s)
    if add:
        s = s.replace('</urlset>', add + '</urlset>')
        open(p, 'w', encoding='utf-8').write(s)
    return add.count('<url>')
