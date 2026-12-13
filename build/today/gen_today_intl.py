"""나라별 '오늘의 계산' 글 만들기 (배포 때 실행, gen_today_us.py 다음). 인구 많은 5개국: 인도(in)·인도네시아(id)·브라질(br)·러시아(ru)·멕시코(mx).
글 원본: build/today/posts_intl/<cc>/YYYY-MM-DD-slug.html
  첫 줄: <!--meta {"title","desc","h1","lead","calc":"/<cc>/....html","calc_label"} -->, 나머지는 본문(section class="card" 들).
  쓸 수 있는 클래스: card, ex(+p.t), scroll, table.tbl(tr.hl, td.r), formula, note, res, details.faq  (미국판과 같음)
사진: build/today/img_intl/<cc>/<slug>/N.webp -> /<cc>/today/img/<slug>/N.webp (글 안에서는 img/<slug>/N.webp)
틀: 그 나라 배포본 계산기 페이지(TPL)의 머리·브랜드·꼬리.
결과: _site/<cc>/today/<slug>.html, _site/<cc>/today/index.html(목록), sitemap.xml 에 추가. 나라 메인(/<cc>/)에는 넣지 않는다.
사용: python3 build/today/gen_today_intl.py _site [cc ...]"""
import glob, html, json, os, re, shutil, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
only = sys.argv[2:]
B = 'https://honglifecalc.com'
HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda s: html.escape(s, quote=True)

C = {
 'in': dict(lang='en-IN', tpl='in/sip-calculator.html', home='India Calculators', name="Today's Math",
            kick='Hong Life Calculators', prev='← Previous', next='Next →', cta='Open the full calculator',
            ctanote='Plug in your own numbers. Nothing you type leaves your browser.', more='More posts',
            ltitle="Today's Math India | The numbers in today's news, worked out",
            ldesc="Income tax, EPF, EMIs, rates and salaries from today's Indian headlines and searches, worked out step by step with sources and a small calculator in every post.",
            llead='The money numbers people in India are searching for today, worked out with real figures and sources.',
            date=lambda y, m, d: f'{d} {["January","February","March","April","May","June","July","August","September","October","November","December"][m-1]} {y}'),
 'id': dict(lang='id-ID', tpl='id/kalkulator-bunga-majemuk.html', home='Kalkulator Indonesia', name='Hitungan Hari Ini',
            kick='Hong Life Calculators', prev='← Sebelumnya', next='Berikutnya →', cta='Buka kalkulator lengkap',
            ctanote='Masukkan angka Anda sendiri. Data yang Anda ketik tidak keluar dari browser.', more='Artikel lain',
            ltitle='Hitungan Hari Ini | Angka di berita hari ini, dihitung jelas',
            ldesc='Pajak, gaji, BPJS, cicilan, bunga dan bantuan dari berita dan pencarian hari ini di Indonesia, dihitung langkah demi langkah dengan sumber dan kalkulator kecil di setiap artikel.',
            llead='Angka uang yang sedang dicari orang Indonesia hari ini, dihitung dengan data resmi dan sumbernya.',
            date=lambda y, m, d: f'{d} {["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"][m-1]} {y}'),
 'br': dict(lang='pt-BR', tpl='br/calculadora-juros-compostos.html', home='Calculadoras Brasil', name='Conta do Dia',
            kick='Hong Life Calculators', prev='← Anterior', next='Próximo →', cta='Abrir a calculadora completa',
            ctanote='Coloque os seus números. Nada do que você digita sai do seu navegador.', more='Mais posts',
            ltitle='Conta do Dia | Os números das notícias de hoje, calculados',
            ldesc='Salário, INSS, IR, FGTS, juros e benefícios das notícias e buscas de hoje no Brasil, calculados passo a passo com fontes e uma calculadora em cada post.',
            llead='Os números de dinheiro que os brasileiros estão buscando hoje, calculados com dados oficiais e fontes.',
            date=lambda y, m, d: f'{d} de {["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"][m-1]} de {y}'),
 'ru': dict(lang='ru-RU', tpl='ru/compound-interest-calculator.html', home='Калькуляторы', name='Расчёт дня',
            kick='Hong Life Calculators', prev='← Предыдущий', next='Следующий →', cta='Открыть полный калькулятор',
            ctanote='Введите свои числа. Данные не покидают ваш браузер.', more='Другие статьи',
            ltitle='Расчёт дня | Цифры из сегодняшних новостей — с расчётом',
            ldesc='Налоги, зарплата, пенсии, вклады, ставки и пособия из сегодняшних новостей и запросов в России — пошаговый расчёт с источниками и калькулятором в каждой статье.',
            llead='Денежные вопросы, которые сегодня ищут в России, — посчитаны по официальным данным, с источниками.',
            date=lambda y, m, d: f'{d} {["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"][m-1]} {y} г.'),
 'mx': dict(lang='es-MX', tpl='mx/calculadora-interes-compuesto.html', home='Calculadoras México', name='La Cuenta de Hoy',
            kick='Hong Life Calculators', prev='← Anterior', next='Siguiente →', cta='Abrir la calculadora completa',
            ctanote='Pon tus propios números. Nada de lo que escribes sale de tu navegador.', more='Más artículos',
            ltitle='La Cuenta de Hoy | Los números de las noticias de hoy, calculados',
            ldesc='Salario, ISR, aguinaldo, IMSS, Afore, tasas y apoyos de las noticias y búsquedas de hoy en México, calculados paso a paso con fuentes y una calculadora en cada artículo.',
            llead='Los números de dinero que hoy buscan en México, calculados con datos oficiales y fuentes.',
            date=lambda y, m, d: f'{d} de {["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"][m-1]} de {y}'),
}

CSS = ('<style id="today-css">'
       '.today .card{margin-bottom:14px}.today h2{margin-top:0}.today ul{padding-left:20px}.today li{margin-bottom:6px;line-height:1.6}'
       '.today p{line-height:1.7}.today .scroll{overflow-x:auto}.today table{border-collapse:collapse;width:100%}'
       '.today th,.today td{padding:8px 6px;border-bottom:1px solid #E3E7EE;text-align:left;font-size:14px}.today .r{text-align:right;white-space:nowrap}'
       '.today tr.hl td{background:#FFF6E3}.today .ex{background:#F6F8FB;border:1px solid #E3E7EE;border-radius:12px;padding:12px 14px;margin:12px 0}'
       '.today .ex .t{font-weight:700;margin:0 0 8px;font-size:14px}.today .formula{background:#EEF2FF;border-radius:10px;padding:10px 12px;font-weight:700;margin:10px 0;overflow-wrap:anywhere}'
       '.today .res{font-weight:700;color:#12305C}.today details.faq{border-bottom:1px solid #E3E7EE;padding:10px 0}.today details.faq summary{cursor:pointer;font-weight:700}'
       '.today details.faq div{margin-top:8px;line-height:1.7}.today .kick{font-size:13px;color:#64748B}'
       '.today input,.today select{max-width:100%;box-sizing:border-box}.today img{max-width:100%}'
       '.crumb{font-size:13px;margin:0 0 10px;color:#64748B}.crumb a{color:inherit}'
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

def build(cc, cfg):
    srcs = sorted(glob.glob(os.path.join(HERE, 'posts_intl', cc, '*.html')))
    if not srcs: return 0
    tplf = os.path.join(root, cfg['tpl'])
    if not os.path.isfile(tplf):
        print(f'today-{cc}: template missing, skipped'); return 0
    tpl = open(tplf, encoding='utf-8').read()
    head, rest = tpl.split('</head>', 1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    head = re.sub(r'<link rel="alternate"[^>]*hreflang[^>]*>\s*', '', head)
    head = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', head)
    bm = re.search(r'<div class="brand">.*?</div></div>', rest, re.S)
    brand = bm.group(0) if bm else ''
    foot = rest[rest.find('<footer'):] if '<footer' in rest else '</body></html>'
    foot = re.sub(r'<script>(?:(?!</script>).)*</script>', '', foot, flags=re.S)
    if '</body>' not in foot: foot += '</body></html>'
    ogm = re.search(r'<meta property="og:image" content="([^"]*)"', head)
    OG_FB = (ogm.group(1), '1200', '630', cfg['name'], 'image/png') if ogm else None
    base = f'{B}/{cc}/today/'

    def make_head(title, desc, url, ld, og=None):
        h = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', head, count=1, flags=re.S)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
        h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, count=1)
        for p, v in (('og:title', title), ('og:description', desc), ('og:image:alt', title)):
            h = re.sub(r'(<meta property="' + p + r'" content=")[^"]*', lambda m, v=v: m.group(1) + esc(v), h, count=1)
        h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, count=1)
        h = re.sub(r'(<meta name="twitter:(?:title)" content=")[^"]*', lambda m: m.group(1) + esc(title), h, count=1)
        h = re.sub(r'(<meta name="twitter:(?:description)" content=")[^"]*', lambda m: m.group(1) + esc(desc), h, count=1)
        if og:
            h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
            h = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + og[0], h, count=1)
            h = re.sub(r'(<meta property="og:image:type" content=")[^"]*', lambda m: m.group(1) + og[4], h, count=1)
            h = re.sub(r'(<meta property="og:image:width" content=")[^"]*', lambda m: m.group(1) + og[1], h, count=1)
            h = re.sub(r'(<meta property="og:image:height" content=")[^"]*', lambda m: m.group(1) + og[2], h, count=1)
            h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + esc(og[3]), h, count=1)
        lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
        return h.replace('<meta name="viewport"', lds + '<meta name="viewport"', 1) + CSS + '</head>'

    def first_img(body):
        im = re.search(r'<img src="(img/[^"]+)" width="(\d+)" height="(\d+)"[^>]*?alt="([^"]*)"', body)
        return (base + im.group(1), im.group(2), im.group(3), html.unescape(im.group(4)), 'image/webp') if im else OG_FB

    crumb = lambda items: '<nav class="crumb" aria-label="Breadcrumb">' + ' › '.join(
        f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in items) + '</nav>'
    hero = lambda kicker, h1, lead, nav='': f'<header class="hero"><div class="in">{nav}<span class="year">{kicker}</span><h1>{h1}</h1><p>{lead}</p></div></header>'

    posts = []
    for f in srcs:
        src = open(f, encoding='utf-8').read()
        m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->', src, re.S)
        if not m: continue
        meta = json.loads(m.group(1)); body = src[m.end():]
        slug = os.path.basename(f)[:-5]
        meta.update(date=slug[:10], slug=slug, url=base + slug + '.html')
        posts.append((meta, body))
    if not posts: return 0
    posts.sort(key=lambda p: p[0]['date'], reverse=True)
    out = os.path.join(root, cc, 'today'); os.makedirs(out, exist_ok=True)
    imgd = os.path.join(HERE, 'img_intl', cc)
    if os.path.isdir(imgd): shutil.copytree(imgd, os.path.join(out, 'img'), dirs_exist_ok=True)
    org = {'@type': 'Organization', 'name': 'Hong Life Calculators', 'url': f'{B}/{cc}/'}
    for i, (m, body) in enumerate(posts):
        y, mo, d = (int(x) for x in m['date'].split('-'))
        ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': cfg['home'], 'item': f'{B}/{cc}/'},
                {'@type': 'ListItem', 'position': 2, 'name': cfg['name'], 'item': base},
                {'@type': 'ListItem', 'position': 3, 'name': m['title'], 'item': m['url']}]},
              {'@context': 'https://schema.org', '@type': 'Article', 'headline': re.sub('<[^>]+>', '', m.get('h1', m['title']))[:110],
               'description': m['desc'], 'inLanguage': cfg['lang'], 'mainEntityOfPage': m['url'], 'datePublished': m['date'],
               'dateModified': m.get('modified', m['date']), 'author': org, 'publisher': org}]
        faqs = re.findall(r'<details class="faq"><summary>(.*?)</summary>\s*<div>(.*?)</div></details>', body, re.S)
        if faqs:
            ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': re.sub('<[^>]+>', '', q).strip(),
                 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a).strip()}} for q, a in faqs]})
        nav = []
        if i + 1 < len(posts): nav.append(f'<a href="{posts[i+1][0]["slug"]}.html">{cfg["prev"]}: {esc(posts[i+1][0]["title"])}</a>')
        if i > 0: nav.append(f'<a href="{posts[i-1][0]["slug"]}.html">{cfg["next"][:-2]}: {esc(posts[i-1][0]["title"])} →</a>')
        cta = (f'<section class="card cta"><a class="tbtn" href="{m["calc"]}">{esc(m.get("calc_label", cfg["cta"]))} →</a>'
               f'<p class="note">{esc(cfg["ctanote"])}</p></section>') if m.get('calc') else ''
        pn = f'<nav class="card" aria-label="{esc(cfg["more"])}" style="display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between">{"".join(nav)}</nav>' if nav else ''
        page = (make_head(m['title'], m['desc'], m['url'], ld, first_img(body)) + '<body class="today">' + brand
                + hero(f'{cfg["name"]} · {cfg["date"](y, mo, d)} · {cfg["kick"]}', m.get('h1', esc(m['title'])), m.get('lead', esc(m['desc'])),
                       crumb([(cfg['home'], f'/{cc}/'), (cfg['name'], f'/{cc}/today/'), (m['title'], '')]))
                + '<main class="wrap">' + cta + '<article>' + body + '</article>' + pn + '</main>' + foot)
        open(os.path.join(out, m['slug'] + '.html'), 'w', encoding='utf-8').write(page)
    items = ''.join(f'<li><a href="{m["slug"]}.html"><b>{esc(m["title"])}</b></a><span class="kick" style="display:block">{m["date"]} · {esc(m["desc"][:110])}…</span></li>' for m, _ in posts)
    lst = (make_head(cfg['ltitle'], cfg['ldesc'], base, [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': cfg['name'], 'url': base, 'inLanguage': cfg['lang']}], OG_FB)
           + '<body class="today">' + brand + hero(cfg['kick'], cfg['name'], cfg['llead'], crumb([(cfg['home'], f'/{cc}/'), (cfg['name'], '')]))
           + f'<main class="wrap"><section class="card"><ol class="tlist">{items}</ol></section></main>' + foot)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(lst)
    smf = os.path.join(root, 'sitemap.xml')
    if os.path.isfile(smf):
        sm = open(smf, encoding='utf-8').read()
        add = ''.join(f'<url><loc>{u}</loc><lastmod>{d}</lastmod></url>' for u, d in [(base, posts[0][0]['date'])] + [(m['url'], m['date']) for m, _ in posts] if f'<loc>{u}</loc>' not in sm)
        open(smf, 'w', encoding='utf-8').write(sm.replace('</urlset>', add + '</urlset>', 1))
    return len(posts)

for cc, cfg in C.items():
    if only and cc not in only: continue
    n = build(cc, cfg)
    if n: print(f'today-{cc} posts:', n)
