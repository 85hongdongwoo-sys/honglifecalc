"""Today's Math (US) — 미국판 '오늘의 계산' 글 만들기 (배포 때 실행, 한국판 gen_today.py 다음).
글 원본: build/today/posts_us/YYYY-MM-DD-slug.html
  첫 줄: <!--meta {"title": "...", "desc": "...", "h1": "...", "lead": "...", "calc": "/us/....html", "calc_label": "..."} -->
  나머지: 본문(section class="card" 들). 쓸 수 있는 클래스: card, ex(+p.t), scroll, table.tbl(tr.hl, td.r), formula, note, res, details.faq
틀: 배포본 /us/compound-interest-calculator.html 의 머리·브랜드·꼬리(us.css, 광고·분석 태그 동일).
결과: _site/us/today/<slug>.html, _site/us/today/index.html(목록), sitemap.xml 에 추가. /us/ 메인에는 넣지 않는다."""
import glob, html, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
B = 'https://honglifecalc.com'
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(root, 'us', 'compound-interest-calculator.html')
srcs = sorted(glob.glob(os.path.join(HERE, 'posts_us', '*.html')))
if not srcs:
    print('today-us: no posts'); sys.exit(0)
if not os.path.isfile(TPL):
    print('today-us: template missing, skipped'); sys.exit(0)
tpl = open(TPL, encoding='utf-8').read()
head, rest = tpl.split('</head>', 1)
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
head = re.sub(r'<link rel="alternate"[^>]*hreflang[^>]*>\s*', '', head)
head = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', head)
brand = re.search(r'<div class="brand">.*?</div></div>', rest, re.S)
brand = brand.group(0) if brand else ''
foot = rest[rest.find('<footer'):] if '<footer' in rest else '</body></html>'
foot = re.sub(r'<script>(?:(?!</script>).)*</script>', '', foot, flags=re.S)  # 계산기 전용 인라인 스크립트 제거
if '</body>' not in foot: foot += '</body></html>'
esc = lambda s: html.escape(s, quote=True)
CSS = ('<style id="today-css">'
       '.today .card{margin-bottom:14px}.today h2{margin-top:0}.today ul{padding-left:20px}.today li{margin-bottom:6px;line-height:1.6}'
       '.today p{line-height:1.7}.today .scroll{overflow-x:auto}.today table{border-collapse:collapse;width:100%}'
       '.today th,.today td{padding:8px 6px;border-bottom:1px solid #E3E7EE;text-align:left;font-size:14px}.today .r{text-align:right;white-space:nowrap}'
       '.today tr.hl td{background:#FFF6E3}.today .ex{background:#F6F8FB;border:1px solid #E3E7EE;border-radius:12px;padding:12px 14px;margin:12px 0}'
       '.today .ex .t{font-weight:700;margin:0 0 8px;font-size:14px}.today .formula{background:#EEF2FF;border-radius:10px;padding:10px 12px;font-weight:700;margin:10px 0;overflow-wrap:anywhere}'
       '.today .res{font-weight:700;color:#12305C}.today details.faq{border-bottom:1px solid #E3E7EE;padding:10px 0}.today details.faq summary{cursor:pointer;font-weight:700}'
       '.today details.faq div{margin-top:8px;line-height:1.7}.today .kick{font-size:13px;color:#64748B}'
       '.today input,.today select{max-width:100%;box-sizing:border-box}'
       '.crumb{font-size:13px;margin:0 0 10px;color:#64748B}.crumb a{color:inherit}'
       # 한국판 '오늘의 계산'과 같은 배치: 가운데 900px, 위치 표시→작은 글씨→제목→설명, 띠·칩 없이, 번호 목록, 진한 계산기 버튼
       'html:not(#hlz) body.today .hero{max-width:868px!important;width:calc(100% - 32px)!important;box-sizing:border-box!important;margin:14px auto!important;padding:16px 18px 20px!important;border:1px solid #E6DFCB!important;border-radius:18px!important;background:#FFFCF4!important;box-shadow:none!important;color:#2A2620!important}html:not(#hlz) body.today .hero h1{color:#2A2620!important}html:not(#hlz) body.today .hero .in::after{display:none!important}'
       'html:not(#hlz) body.today .hero .in{max-width:none!important;padding:0!important;margin:0!important}'
       'html:not(#hlz) body.today .hero .crumb{padding:0!important;margin:0 0 14px!important}'
       'html:not(#hlz) body.today .hero .year{display:block!important;background:none!important;border:0!important;padding:0!important;border-radius:0!important;margin:0 0 6px!important;font-size:13px!important;font-weight:700!important;color:#5C574C!important;letter-spacing:.02em!important}'
       'html:not(#hlz) body.today .hero p{font-size:16px!important;line-height:1.6!important;max-width:700px!important;margin:10px 0 0!important}'
       'html:not(#hlz) body.today main.wrap{max-width:900px!important;margin:0 auto!important;padding:0 16px 48px!important;box-sizing:border-box!important}'
       'html:not(#hlz) .today ol.tlist{counter-reset:s!important;list-style:none!important;padding:0!important;margin:0!important}'
       'html:not(#hlz) .today ol.tlist li{counter-increment:s!important;position:relative!important;padding-left:38px!important;margin:10px 0!important}'
       'html:not(#hlz) .today ol.tlist li::before{content:counter(s);position:absolute!important;left:0!important;top:1px!important;width:26px!important;height:26px!important;border-radius:50%!important;background:#2A2620!important;color:#fff!important;font-weight:800!important;font-size:14px!important;display:grid!important;place-items:center!important}'
       'html:not(#hlz) .today ol.tlist li a{color:#2A2620!important}.today ol.tlist .kick{font-size:13px!important;color:#64748B!important}'
       'html:not(#hlz) .today .cta{border:2px solid #C9A04A!important}'
       'html:not(#hlz) .today .cta a.tbtn{display:flex!important;align-items:center!important;justify-content:center!important;width:100%!important;box-sizing:border-box!important;min-height:48px!important;padding:14px 24px!important;border-radius:12px!important;background:#2A2620!important;color:#fff!important;font-weight:700!important;font-size:17px!important;text-decoration:none!important;box-shadow:0 4px 0 #0A1E3E!important;text-align:center!important}'
       'html:not(#hlz) .today .cta .note{margin:10px 0 0!important}'
       '</style>')

def make_head(title, desc, url, ld, og=None):
    h = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', head, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
    if og:  # 글 대표 사진: 본문 첫 사진을 og:image·twitter:image 로 (틀의 다른 페이지 사진이 뜨지 않게)
        h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
        h = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
        h = re.sub(r'(<meta property="og:image:type" content=")[^"]*', lambda m: m.group(1) + og[4], h, count=1)
        h = re.sub(r'(<meta property="og:image:width" content=")[^"]*', lambda m: m.group(1) + og[1], h, count=1)
        h = re.sub(r'(<meta property="og:image:height" content=")[^"]*', lambda m: m.group(1) + og[2], h, count=1)
        h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + esc(og[3]), h, count=1)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return h.replace('<meta name="viewport"', lds + '<meta name="viewport"', 1) + CSS + '</head>'

OG_FB = (f'{B}/assets/og/us.png', '1200', '630', "Hong Life Calculators - Today's Math", 'image/png')  # 사진 없는 글·목록: 사이트 기본 대표 사진
def first_img(m, body):
    im = re.search(r'<img src="(img/[^"]+)" width="(\d+)" height="(\d+)"[^>]*?alt="([^"]*)"', body)
    return (f'{B}/us/today/' + im.group(1), im.group(2), im.group(3), html.unescape(im.group(4)), 'image/webp') if im else OG_FB

def crumb(items):
    return '<nav class="crumb" aria-label="Breadcrumb">' + ' › '.join(
        f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in items) + '</nav>'

def hero(kicker, h1, lead, nav=''):
    return f'<header class="hero"><div class="in">{nav}<span class="year">{kicker}</span><h1>{h1}</h1><p>{lead}</p></div></header>'

MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
posts = []
for f in srcs:
    src = open(f, encoding='utf-8').read()
    m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->', src, re.S)
    if not m: continue
    meta = json.loads(m.group(1)); body = src[m.end():]
    slug = os.path.basename(f)[:-5]
    meta.update(date=slug[:10], slug=slug, url=f'{B}/us/today/{slug}.html')
    posts.append((meta, body))
posts.sort(key=lambda p: p[0]['date'], reverse=True)
os.makedirs(os.path.join(root, 'us', 'today'), exist_ok=True)
if os.path.isdir(os.path.join(HERE, 'img_us')):  # 글 사진: build/today/img_us/<slug>/N.webp -> /us/today/img/<slug>/N.webp
    import shutil
    shutil.copytree(os.path.join(HERE, 'img_us'), os.path.join(root, 'us', 'today', 'img'), dirs_exist_ok=True)
lurl = f'{B}/us/today/'
for i, (m, body) in enumerate(posts):
    y, mo, d = m['date'].split('-')
    nice = f'{MON[int(mo)-1]} {int(d)}, {y}'
    ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'US Calculators', 'item': f'{B}/us/'},
            {'@type': 'ListItem', 'position': 2, 'name': "Today's Math", 'item': lurl},
            {'@type': 'ListItem', 'position': 3, 'name': m['title'], 'item': m['url']}]},
          {'@context': 'https://schema.org', '@type': 'Article', 'headline': re.sub('<[^>]+>', '', m.get('h1', m['title']))[:110], 'description': m['desc'],
           'inLanguage': 'en-US', 'mainEntityOfPage': m['url'], 'datePublished': m['date'], 'dateModified': m.get('modified', m['date']),
           'author': {'@type': 'Organization', 'name': 'Hong Life Calculators', 'url': f'{B}/us/'},
           'publisher': {'@type': 'Organization', 'name': 'Hong Life Calculators', 'url': f'{B}/us/'}}]
    faqs = re.findall(r'<details class="faq"><summary>(.*?)</summary>\s*<div>(.*?)</div></details>', body, re.S)
    if faqs:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': re.sub('<[^>]+>', '', q).strip(),
             'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a).strip()}} for q, a in faqs]})
    nav = []
    if i + 1 < len(posts): nav.append(f'<a href="{posts[i+1][0]["slug"]}.html">← Previous: {esc(posts[i+1][0]["title"])}</a>')
    if i > 0: nav.append(f'<a href="{posts[i-1][0]["slug"]}.html">Next: {esc(posts[i-1][0]["title"])} →</a>')
    cta = (f'<section class="card cta"><a class="tbtn" href="{m["calc"]}">'
           f'{esc(m.get("calc_label", "Open the full calculator"))} →</a><p class="note">Plug in your own numbers. Nothing you type leaves your browser.</p></section>') if m.get('calc') else ''
    pn = f'<nav class="card" aria-label="More posts" style="display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between">{"".join(nav)}</nav>' if nav else ''
    page = (make_head(m['title'], m['desc'], m['url'], ld, first_img(m, body)) + '<body class="today">' + brand
            + hero(f"Today's Math · {nice} · Hong Life Calculators", m.get('h1', esc(m['title'])), m.get('lead', esc(m['desc'])),
                   crumb([('US Calculators', '/us/'), ("Today's Math", '/us/today/'), (m['title'], '')]))
            + '<main class="wrap">'
            + cta + '<article>' + body + '</article>' + pn + '</main>' + foot)
    open(os.path.join(root, 'us', 'today', m['slug'] + '.html'), 'w', encoding='utf-8').write(page)
items = ''.join(f'<li><a href="{m["slug"]}.html"><b>{esc(m["title"])}</b></a><span class="kick" style="display:block">{m["date"]} · {esc(m["desc"][:110])}…</span></li>' for m, _ in posts)
lst = (make_head("Today's Math | The numbers in today's news, worked out", "Taxes, rates, paychecks and benefits from today's US headlines and searches, worked out step by step with sources and a small calculator in every post.", lurl,
                 [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': "Today's Math", 'url': lurl, 'inLanguage': 'en-US'}], OG_FB)
       + '<body class="today">' + brand + hero('Hong Life Calculators', "Today's Math", "The money numbers people are searching for today, worked out with real figures and sources. New posts every day.",
                                                 crumb([('US Calculators', '/us/'), ("Today's Math", '')]))
       + '<main class="wrap">'
       + f'<section class="card"><ol class="tlist">{items}</ol></section></main>' + foot)
open(os.path.join(root, 'us', 'today', 'index.html'), 'w', encoding='utf-8').write(lst)
smf = os.path.join(root, 'sitemap.xml')
if os.path.isfile(smf):
    sm = open(smf, encoding='utf-8').read()
    add = ''.join(f'<url><loc>{u}</loc><lastmod>{d}</lastmod></url>' for u, d in [(lurl, posts[0][0]['date'])] + [(m['url'], m['date']) for m, _ in posts] if u not in sm)
    open(smf, 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>', 1))
print('today-us posts:', len(posts))
