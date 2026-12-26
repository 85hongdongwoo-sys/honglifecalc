"""계산기 페이지 아래에 그 나라 언어로 쓴 '자세한 안내' 글을 붙인다 — 배포 때 실행 (2026-11-28).
글은 build/guides/<페이지 경로>.html 에 페이지마다 따로 둔다 (예: build/guides/uk/income-tax-calculator.html).
- 위치: 관련 링크 묶음(<!--hl:related-->) 바로 앞, 없으면 </main> 앞
- 글 안의 <details class="g-q"> 질문·답은 페이지의 FAQPage 구조화 데이터에 합친다 (없으면 새로 만든다)
- /assets/hl-guide.css 를 붙인다
Usage: python3 build/patch_guide.py _site"""
import html, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
GDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides')
CSS = '<link rel="stylesheet" href="/assets/hl-guide.css?v=2" id="hl-guide-css">'
MARK = '<!--hl:guide-->'
Q = re.compile(r'<details class="g-q"><summary>(.*?)</summary><div>(.*?)</div></details>', re.S)
TF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kw', 'titles_guides.json')
TT = json.load(open(TF, encoding='utf-8')) if os.path.isfile(TF) else {}  # 실제 검색어로 고른 제목·H1·설명 (2026-12-26)


def retitle(page, d):
    e = lambda x: html.escape(x, quote=True)
    page = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s | Hong Life</title>' % e(d['title']), page, count=1)
    page = re.sub(r'<h1([^>]*)>.*?</h1>', lambda m: '<h1%s>%s</h1>' % (m.group(1), e(d['h1'])), page, count=1, flags=re.S)
    for k, v in (('description', d['desc']), ('og:title', d['title']), ('twitter:title', d['title']), ('og:description', d['desc']), ('twitter:description', d['desc'])):
        page = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, lambda m: m.group(1) + e(v), page, count=1)
    return page


LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def text(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def add_faq(page, qs):
    items = [{'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qs]
    done = False

    def rep(m):
        nonlocal done
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        nodes = d.get('@graph', [d]) if isinstance(d, dict) else d
        for n in nodes:
            if isinstance(n, dict) and n.get('@type') == 'FAQPage' and not done:
                have = {e.get('name') for e in n.get('mainEntity', [])}
                n.setdefault('mainEntity', []).extend(i for i in items if i['name'] not in have)
                done = True
                return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
        return m.group(0)
    page = LD.sub(rep, page)
    if not done and items:
        block = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': items}, ensure_ascii=False)
        page = page.replace('</head>', '<script type="application/ld+json">' + block + '</script></head>', 1)
    return page


SRC_NOIDX = '<meta name="robots" content="noindex,follow">'
opened = []
# 번역에서 빠진 말 바로잡기 (안내 글을 붙여 검색에 여는 쪽만)
WORDS = {
    'ko/loan-calculator.html': [('$250,000 주택담보대출을 연 6.5%, 30년으로 빌리면 월 약 $1,580입니다', '3억 원을 연 4%, 30년으로 빌리면 월 약 143만 2천 원입니다')],
    'us/tax-refund/when-will-i-get-my-tax-refund-2027.html': [('as of November 3, 2026', 'as of December 26, 2026'),
        ('Take Tasha, a head of household earning $50,000 with one child. Our <a href="tax-refund-on-50000-salary.html">$50,000 estimate</a> shows a refund of about $2,455, including $0 of refundable ACTC. Because of that ACTC, filing on opening day doesn’t help much: her refund still can’t leave before mid-February.', 'Take Tasha, a head of household earning $30,000 with one child. At that wage her return usually includes the Earned Income Tax Credit, so filing on opening day doesn’t help much: the whole refund still can’t leave before mid-February.')],  # 검토: ACTC 0달러인데 그 때문에 늦는다던 예시
    'us/2027-tax-brackets.html': [('$2,200 per child for 2025–2026 and indexed for inflation after that; the 2027 amount will be in the IRS release.', 'up to $2,200 per child for 2026 and $2,300 for 2027, of which up to $1,800 is refundable in 2027.')],
    'tw/home/dog-food-amount-calculator.html': [('十二運星', '生命階段'), ('幼犬< 4 months (3.0)', '未滿4個月的幼犬（3.0）'), ('幼犬&lt; 4 months (3.0)', '未滿4個月的幼犬（3.0）')],
    'jp/home/dog-food-amount-calculator.html': [('十二運星', 'ライフステージ'), ('子犬< 4 months (3.0)', '生後4か月未満の子犬（3.0）'), ('子犬&lt; 4 months (3.0)', '生後4か月未満の子犬（3.0）')],
    'jp/money/price-per-square-foot-calculator.html': [('坪（韓国のピョン）', '坪'), ('坪（ピョン）：韓国の伝統的な単位で', '坪：日本や韓国で使われてきた単位で'), ('坪（ピョン）', '坪')],
    'jp/math/probability-calculator.html': [('P(A and B), independent', 'AかつB（独立）'), ('P(A or B), independent', 'AまたはB（独立）'), ('P(exactly one), independent', 'ちょうど一方（独立）'), ('P(neither), independent', 'どちらでもない（独立）'), ('P(not A)', 'Aでない')],
    'jp/math/pie-chart-calculator.html': [('Rent 1200', '家賃 1200'), ('Food 450', '食費 450'), ('Transport 200', '交通費 200'), ('Utilities 150', '光熱費 150'), ('Savings 300', '貯金 300'), ('Other 200', 'その他 200')],
}
# 도형의 높이가 '사람 키·길이'로 옮겨진 말 고치기 (2026-12-27)
for _l, _a, _b in (('jp', '身長', '高さ'), ('zh', '身高', '高'), ('tw', '身高', '高'), ('ru', 'Рост', 'Высота'), ('hi', 'लंबाई', 'ऊँचाई'), ('nl', 'Lengte', 'Hoogte'), ('ar', 'الطول', 'الارتفاع')):
    for _p in ('cone', 'trapezoid', 'cylinder', 'area-of-triangle'):
        WORDS.setdefault('%s/math/%s-calculator.html' % (_l, _p), []).extend((x % _a, x % _b) for x in (
            '<span>%s</span><input', 'HLesc("%s")', ' %s</span></div>', '>%s</text>', '>%s → ', '<th>%s</th>'))
n = 0
for dp, dn, fn in os.walk(GDIR):
    for f in fn:
        if not f.endswith('.html'):
            continue
        rel = os.path.relpath(os.path.join(dp, f), GDIR)
        target = os.path.join(root, rel)
        if not os.path.isfile(target):
            print('no page for guide:', rel); continue
        page = open(target, encoding='utf-8').read()
        if MARK in page:
            continue
        # 번역 공용 쪽은 원본에 검색 제외가 들어 있음 → 그 나라 글을 새로 쓴 쪽만 풀고 사이트맵에 넣는다 (2026-12-26)
        # 5% 문턱(patch_simgate)은 그대로 적용되고, noindex_list.txt 로 제외한 쪽("noindex, follow")은 안 건드림
        if '<!--hl:tr' in page[:6000] and SRC_NOIDX in page[:6000]:
            page = page.replace(SRC_NOIDX, '', 1); opened.append(rel)
        for a, b in WORDS.get(rel.replace(os.sep, '/'), []):
            page = page.replace(a, b)
        g = open(os.path.join(dp, f), encoding='utf-8').read().strip()
        g = MARK + g
        if '<!--hl:related-->' in page:
            page = page.replace('<!--hl:related-->', g + '<!--hl:related-->', 1)
        elif '</main>' in page:
            page = page.replace('</main>', g + '</main>', 1)
        else:
            page = page.replace('<footer', g + '<footer', 1)
        if 'id="hl-guide-css"' not in page:
            page = page.replace('</head>', CSS + '</head>', 1)
        page = add_faq(page, Q.findall(g))
        if '/' + rel.replace(os.sep, '/') in TT:
            page = retitle(page, TT['/' + rel.replace(os.sep, '/')])
        open(target, 'w', encoding='utf-8').write(page); n += 1
print('guides added:', n)
for rel, L in WORDS.items():  # 안내 글이 없는 쪽의 말 고치기
    fp = os.path.join(root, rel)
    if not os.path.isfile(os.path.join(GDIR, rel)) and os.path.isfile(fp):
        x = open(fp, encoding='utf-8').read(); y = x
        for a, b in L:
            y = y.replace(a, b)
        if y != x:
            open(fp, 'w', encoding='utf-8').write(y)
sm = os.path.join(root, 'sitemap.xml')
if opened and os.path.isfile(sm):
    x = open(sm, encoding='utf-8').read()
    new = [r for r in sorted(opened) if f'<loc>https://honglifecalc.com/{r}</loc>' not in x]
    x = x.replace('</urlset>', ''.join(f'  <url><loc>https://honglifecalc.com/{r}</loc></url>\n' for r in new) + '</urlset>')
    open(sm, 'w', encoding='utf-8').write(x)
print('guide: 검색 제외를 푼 번역 쪽', len(opened))
