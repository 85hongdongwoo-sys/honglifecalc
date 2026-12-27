"""깊은 공용 쪽 만들기 (2026-12-27): 언어마다 한 쪽. 새 디자인(patch_redesign.py) 바로 앞에서 실행.
같은 언어의 이미 있는 쪽(머리글·꼬리말·위 막대가 붙은 것)을 틀로 쓰고 가운데만 바꾼다.
사용: python3 build/deep/gen_deep.py _site"""
import html, json, os, re, sys
S = sys.argv[1] if len(sys.argv) > 1 else '_site'
HERE = os.path.dirname(os.path.abspath(__file__)); B = 'https://honglifecalc.com'; V = '1227b'
E = lambda s: html.escape(str(s), quote=True)
rd = lambda f: open(f, encoding='utf-8').read()
P = json.load(open(os.path.join(HERE, 'pages.json'), encoding='utf-8'))
DEC0 = {'JPY', 'KRW', 'IDR', 'ISK', 'HUF', 'COP', 'CLP', 'ARS'}


def num(x, d, es):
    s = f'{x:,.{d}f}'
    if es:
        s = s.replace(',', '§').replace('.', ',').replace('§', '.' if abs(x) >= 1e4 else '')
    return s


def nf(x, es, d=None):
    d = d if d is not None else 2 if x >= 100 else 4 if x >= 1 else 5 if x >= .01 else 7
    s = f'{x:.{d}f}'
    if '.' in s: s = s.rstrip('0').rstrip('.')
    n = len(s.split('.')[1]) if '.' in s else 0
    return num(float(s), n, es)


def mon(x, c, es, two=False):
    d = 0 if not two and c in DEC0 and x >= 100 or abs(x - round(x)) < 1e-9 else 4 if x and x < .1 else 2
    return num(x, d, es) + '\u00a0' + c if es else c + '\u00a0' + num(x, d, es)


def fx(body, lang):
    es = lang == 'es'
    j = json.load(open(os.path.join(S, 'fx/latest.json'))); r = dict(j['rates']); lp = os.path.join(S, 'fx/latam.json')
    for k, v in (json.load(open(lp)) if os.path.isfile(lp) else {}).items(): r[k] = v['usd'] * r['USD']
    rate = lambda a, b: r[b] / r[a]
    miss = [m for m in re.findall(r'data-[cr]="([^"]+)"', body) if any(re.match(r'[A-Z]{3}$', q) and q not in r for q in m.split())]
    for m in miss:  # 못 받은 나라 돈이 든 칸은 줄표
        body = body.replace('data-c="%s"></' % m, '>—</')
    def c(m):
        q = m[1].split(); return m[0] + E(mon(float(q[0]) * rate(q[1], q[2]) * (float(q[3]) if len(q) > 3 else 1), q[2], es, q[0] == '1' and len(q) < 4))
    body = re.sub(r'data-c="([^"]+)"[^>]*>(?=<)', c, body)
    body = re.sub(r'data-r="([^"]+)"[^>]*>(?=<)', lambda m: m[0] + nf(rate(*m[1].split()), es), body)
    a, b = ('EUR', 'USD') if es else ('USD', 'EUR'); x = rate(a, b)
    out = '<div class="x-big"><span>%s =</span><b>%s</b><span>%s</span></div><p style="margin:6px 0 0;font-size:14px;color:var(--sub)">%s%s</p>' % (
        mon(100, a, es), mon(100 * x, b, es), 'Tipo de referencia, sin comisión' if es else 'Reference rate, no fee', 'Banco Central Europeo, ' if es else 'European Central Bank, ', j['date'])
    body = body.replace('id="x-out"></div>', 'id="x-out">' + out + '</div>', 1)
    tb = lambda p, q, A, y: '<tr><th>%s</th><th>%s</th></tr>' % (p, q) + ''.join('<tr><td>%s</td><td>%s</td></tr>' % (nf(n, es, 0), nf(n * y, es, 2)) for n in A)
    N = (1, 5, 10, 20, 50, 100, 500, 1000)
    body = body.replace('id="x-ta"></table>', 'id="x-ta">' + tb(a, b, N, x) + '</table>', 1).replace('id="x-tb"></table>', 'id="x-tb">' + tb(b, a, N, 1 / x) + '</table>', 1)
    return body, j['date']


made = []
for p in P:
    fp = os.path.join(S, p['url'].lstrip('/')); base = os.path.join(S, p['shell'].lstrip('/'))
    src = fp if os.path.isfile(fp) else base
    if not os.path.isfile(src):  # 틀로 쓸 같은 언어 쪽 아무거나
        dd = os.path.dirname(fp)
        src = next((os.path.join(dd, f) for f in sorted(os.listdir(dd)) if f.endswith('.html') and f != 'index.html' and '<header class="hero">' in rd(os.path.join(dd, f))), src) if os.path.isdir(dd) else src
    if not os.path.isfile(src): print('deep: 틀 없음', p['url']); continue
    h = rd(src)
    m0 = re.search(r'<header class="(?:hero|top)"[^>]*>', h); f0 = h.find('<footer')
    if not m0 or f0 < 0 or 'class="rd"' in h: print('deep: 틀 모양 다름', p['url']); continue
    body = rd(os.path.join(HERE, p['body'])); date = p.get('date')
    if p['kind'] == 'fx':
        if not os.path.isfile(os.path.join(S, 'fx/latest.json')): continue
        body, date = fx(body, p['lang'])
    h = re.sub(r'<meta\s+name="(?:robots|googlebot|hl-sim-hold)"[^>]*>\s*', '', h)  # 틀로 쓴 옛 쪽의 검색 막음 표시는 새 쪽에 남기지 않음
    if 'rel="canonical"' not in h: h = h.replace('</head>', '<link rel="canonical" href="x"></head>', 1)
    if 'og:image"' not in h: h = h.replace('</head>', '<meta property="og:image" content="x"></head>', 1)
    url = B + p['url']; t, d = E(p['title']), E(p['desc'])
    for rx, v in ((r'<title>.*?</title>', f'<title>{t}</title>'), (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">'), (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
                  (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">'), (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">'),
                  (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{B}{p["img"]}">'), (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'), (r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{t}">'),
                  (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{t}">'), (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{d}">')):
        h = re.sub(rx, lambda m: v, h, count=1, flags=re.S)
    h = re.sub(r'(?s)<script type="application/ld\+json"[^>]*>.*?</script>', '', h)
    h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', h)
    h = re.sub(r'(?s)<style id="fx-css">.*?</style>|<script>window\.FXCFG=.*?</script>|<script src="/assets/fx\.js[^"]*"[^>]*></script>', '', h)
    h = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % p['lang'], h, count=1)
    strip = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
    qa = [(strip(q), strip(a)) for q, a in re.findall(r'<details[^>]*><summary>(.*?)</summary>\s*<div[^>]*>(.*?)</div>\s*</details>', body, re.S)]
    ld = [{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': p['h1'], 'url': url, 'inLanguage': p['lang'], 'applicationCategory': p['app'], 'operatingSystem': 'Any', 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'dateModified': date},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}]
    alt = ''.join('<link rel="alternate" hreflang="%s" href="%s%s">' % (k, B, u) for k, u in p.get('alt', {}).items())
    h = h.replace('</head>', '<meta name="hl-compact" content="1">' + alt + '<link rel="stylesheet" href="/assets/deep/deep.css?v=%s">' % V + ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False).replace('</', '<\\/') for x in ld) + '</head>', 1)
    m0 = re.search(r'<header class="(?:hero|top)"[^>]*>', h); f0 = h.find('<footer', m0.start())
    main = '<header class="hero"><div class="in"><h1>%s</h1><p>%s</p></div></header>\n<main class="wrap"><div class="x" id="x-root" data-lang="%s">%s</div></main>\n' % (E(p['h1']), E(p['sub']), p['lang'], body)
    h = h[:m0.start()] + main + h[f0:]
    h = h.replace('</body>', '<script src="/assets/deep/%s?v=%s" defer></script></body>' % (p['js'], V), 1)
    h = re.sub(r'(?s)(</footer>.*?)<script>\s*\(function\(\)\{\'use strict\';.*?</script>', r'\1', h, count=1)
    open(fp, 'w', encoding='utf-8').write(h); made.append(p['url'])
    D = os.path.join(S, 'assets/deep'); os.makedirs(D, exist_ok=True)
    for f in ('deep.css', p['js']): open(os.path.join(D, f), 'w', encoding='utf-8').write(rd(os.path.join(HERE, f)))
sm = os.path.join(S, 'sitemap.xml')
if made and os.path.isfile(sm):
    s = rd(sm); add = ''.join('<url><loc>%s%s</loc></url>\n' % (B, u) for u in made if '<loc>%s%s</loc>' % (B, u) not in s)
    open(sm, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>'))
for p in P:  # 검색창 목록
    f = os.path.join(S, 'assets/search/%s.json' % p['lang'])
    if p['url'] in made and os.path.isfile(f):
        j = json.load(open(f, encoding='utf-8'))
        if all(r[1] != p['url'] for r in j['i']):
            near = next((r[2] for r in j['i'] if re.search(r'loan|prestamo', r[1])), 0)
            j['i'].insert(0, [p['h1'], p['url'], near]); json.dump(j, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('deep pages:', made)
