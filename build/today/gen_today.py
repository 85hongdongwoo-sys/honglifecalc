"""'오늘의 계산' 글 만들기 (배포 때 실행, New pages 단계 다음).
글 원본: build/today/posts/YYYY-MM-DD-slug.html
  첫 줄: <!--meta {"title": "...", "desc": "...", "h1": "...", "kicker": "...", "calc": "/ko/....html", "calc_label": "..."} -->
  나머지: 본문(카드 section 들). 사이트 공통 클래스(card, ex, scroll, formula, steps, note)를 그대로 쓴다.
틀: 이미 배포본에 있는 /ko/guide/unemployment-benefit.html 의 머리·꼬리를 빌려 쓴다(디자인·광고·분석 태그 동일).
결과: _site/ko/today/<slug>.html, _site/ko/today/index.html(목록), sitemap.xml 에 추가."""
import glob, html, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
B = 'https://honglifecalc.com'
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(root, 'ko', 'guide', 'unemployment-benefit.html')
if not os.path.isfile(TPL):
    print('today: template missing, skipped'); sys.exit(0)
tpl = open(TPL, encoding='utf-8').read()
head, rest = tpl.split('</head>', 1)
body_open = rest[:rest.find('<div class="wrap">') + len('<div class="wrap">')]
tail = rest[rest.find('<nav class="calc-index"'):] if '<nav class="calc-index"' in rest else rest[rest.find('<footer'):]
tail = re.sub(r'<div>출처:.*?</div>', '<div>숫자는 글 아래 출처의 공식 발표를 기준으로 계산했어요. 개인 상황에 따라 실제 금액은 다를 수 있어요.</div>', tail, count=1, flags=re.S)
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
esc = lambda s: html.escape(s, quote=True)

def make_head(title, desc, url, ld, og=None):
    h = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', head, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', h)
    if og:  # 글 대표 사진: 본문 첫 사진을 og:image·twitter:image 로 (틀의 다른 페이지 사진이 뜨지 않게)
        h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
        h = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
        h = re.sub(r'(<meta property="og:image:type" content=")[^"]*', lambda m: m.group(1) + og[4], h, count=1)
        h = re.sub(r'(<meta property="og:image:width" content=")[^"]*', lambda m: m.group(1) + og[1], h, count=1)
        h = re.sub(r'(<meta property="og:image:height" content=")[^"]*', lambda m: m.group(1) + og[2], h, count=1)
        h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + esc(og[3]), h, count=1)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return h.replace('<meta name="viewport"', lds + '<meta name="viewport"', 1) + '</head>'

OG_FB = (f'{B}/assets/og/home.png', '1200', '630', '홍라이프 계산기 오늘의 계산', 'image/png')  # 사진 없는 글·목록: 사이트 기본 대표 사진
def first_img(m, body):
    im = re.search(r'<img src="(img/[^"]+)" width="(\d+)" height="(\d+)"[^>]*?alt="([^"]*)"', body)
    return (f'{B}/ko/today/' + im.group(1), im.group(2), im.group(3), html.unescape(im.group(4)), 'image/webp') if im else OG_FB

def crumb(items):
    return '<nav class="crumb" aria-label="현재 위치">' + ' › '.join(
        f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in items) + '</nav>'

posts = []
for f in sorted(glob.glob(os.path.join(HERE, 'posts', '*.html'))):
    src = open(f, encoding='utf-8').read()
    m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->', src, re.S)
    if not m: continue
    meta = json.loads(m.group(1)); body = src[m.end():]
    base = os.path.basename(f)[:-5]
    date = base[:10]; slug = base
    url = f'{B}/ko/today/{slug}.html'
    meta.update(date=date, slug=slug, url=url)
    posts.append((meta, body))
posts.sort(key=lambda p: p[0]['date'], reverse=True)
os.makedirs(os.path.join(root, 'ko', 'today'), exist_ok=True)
if os.path.isdir(os.path.join(HERE, 'img')):  # 글 사진: build/today/img/<slug>/N.webp -> /ko/today/img/<slug>/N.webp
    import shutil
    shutil.copytree(os.path.join(HERE, 'img'), os.path.join(root, 'ko', 'today', 'img'), dirs_exist_ok=True)
for i, (m, body) in enumerate(posts):
    y, mo, d = m['date'].split('-')
    ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': f'{B}/ko/'},
            {'@type': 'ListItem', 'position': 2, 'name': '오늘의 계산', 'item': f'{B}/ko/today/'},
            {'@type': 'ListItem', 'position': 3, 'name': m['title'], 'item': m['url']}]},
          {'@context': 'https://schema.org', '@type': 'Article', 'headline': re.sub('<[^>]+>', '', m.get('h1', m['title']))[:110], 'description': m['desc'],
           'inLanguage': 'ko-KR', 'mainEntityOfPage': m['url'], 'datePublished': m['date'], 'dateModified': m.get('modified', m['date']),
           'author': {'@type': 'Organization', 'name': '홍라이프 계산기', 'url': f'{B}/ko/'},
           'publisher': {'@type': 'Organization', 'name': '홍라이프 계산기', 'url': f'{B}/ko/'}}]
    faqs = re.findall(r'<details class="faq"><summary>(.*?)</summary>\s*<div>(.*?)</div></details>', body, re.S)
    if faqs:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': re.sub('<[^>]+>', '', q).strip(),
             'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a).strip()}} for q, a in faqs]})
    nav = []
    if i + 1 < len(posts): nav.append(f'<a href="{posts[i+1][0]["slug"]}.html">← 이전 글: {esc(posts[i+1][0]["title"])}</a>')
    if i > 0: nav.append(f'<a href="{posts[i-1][0]["slug"]}.html">다음 글: {esc(posts[i-1][0]["title"])} →</a>')
    top = (f'{crumb([("홈", "/ko/"), ("오늘의 계산", "/ko/today/"), (m["title"], "")])}'
           f'<header class="top"><p class="kicker">오늘의 계산 · {int(y)}년 {int(mo)}월 {int(d)}일 · 홍라이프 계산기</p>'
           f'<h1>{m.get("h1", esc(m["title"]))}</h1><p class="lead">{m.get("lead", esc(m["desc"]))}</p></header>')
    cta = (f'<section class="card cta"><a class="btn big" href="{m["calc"]}">{esc(m.get("calc_label", "계산기로 내 숫자 넣어 보기"))} →</a>'
           f'<p class="note">숫자만 넣으면 이 글의 계산을 그대로 해 줘요. 입력값은 브라우저 밖으로 나가지 않아요.</p></section>') if m.get('calc') else ''
    pn = f'<nav class="card" aria-label="다른 글" style="display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between">{"".join(nav)}</nav>' if nav else ''
    page = make_head(m['title'], m['desc'], m['url'], ld, first_img(m, body)) + body_open + top + cta + '<article>' + body + '</article>' + pn + tail
    open(os.path.join(root, 'ko', 'today', m['slug'] + '.html'), 'w', encoding='utf-8').write(page)
# 목록
items = ''.join(f'<li><a href="{m["slug"]}.html"><b>{esc(m["title"])}</b></a><span style="display:block;font-size:13px;color:#64748B">{m["date"]} · {esc(m["desc"][:80])}…</span></li>' for m, _ in posts)
lurl = f'{B}/ko/today/'
lst = (make_head('오늘의 계산 | 그날 화제인 숫자를 계산기로 직접 계산해 봤어요', '연금·세금·금리·월급처럼 그날 뉴스와 검색에 많이 나온 숫자를 홍라이프 계산기로 직접 계산하고, 공식 발표를 출처로 정리한 글 모음이에요.', lurl,
                 [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': '오늘의 계산', 'url': lurl, 'inLanguage': 'ko-KR'}], OG_FB)
       + body_open + crumb([('홈', '/ko/'), ('오늘의 계산', '')])
       + '<header class="top"><p class="kicker">홍라이프 계산기</p><h1>오늘의 계산</h1><p class="lead">그날 뉴스와 검색에 많이 나온 숫자를 계산기로 직접 계산해 봤어요. 매일 하나씩 올라와요.</p></header>'
       + f'<section class="card"><ol class="steps" style="list-style:none;padding:0">{items}</ol></section>' + tail)
open(os.path.join(root, 'ko', 'today', 'index.html'), 'w', encoding='utf-8').write(lst)
# 사이트맵
smf = os.path.join(root, 'sitemap.xml')
if os.path.isfile(smf):
    sm = open(smf, encoding='utf-8').read()
    add = ''.join(f'<url><loc>{u}</loc><lastmod>{d}</lastmod></url>' for u, d in [(lurl, posts[0][0]['date'] if posts else '')] + [(m['url'], m['date']) for m, _ in posts] if u not in sm)
    open(smf, 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>', 1))
print('today posts:', len(posts))
