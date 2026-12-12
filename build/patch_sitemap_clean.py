"""마지막 정리 (2026-12-12): 모든 sitemap*.xml 에서 noindex·이동(refresh) 페이지와 없는 페이지를 뺀다.
배포 단계 맨 끝(다른 patch 가 noindex 를 단 뒤)에 실행. 사용: python3 build/patch_sitemap_clean.py _site"""
import glob, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
B = 'https://honglifecalc.com'
bad_cache = {}
def bad(u):
    if u in bad_cache: return bad_cache[u]
    rel = u[len(B):] if u.startswith(B) else None
    r = False
    if rel is not None:
        p = os.path.join(root, rel.lstrip('/') + ('index.html' if rel.endswith('/') else ''))
        if not os.path.isfile(p):
            r = True
        elif p.endswith('.html'):
            h = open(p, encoding='utf-8', errors='ignore').read(12000)
            r = bool(re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', h, re.I) or re.search(r'http-equiv=["\']refresh', h, re.I))
    bad_cache[u] = r
    return r
tot = 0
for f in glob.glob(os.path.join(root, 'sitemap*.xml')):
    s = open(f, encoding='utf-8').read()
    if '<sitemapindex' in s: continue
    n = 0
    def rep(m):
        global n
        loc = re.search(r'<loc>([^<]+)</loc>', m.group(0))
        if loc and bad(loc.group(1).strip()):
            n += 1; return ''
        return m.group(0)
    s2 = re.sub(r'<url>.*?</url>\s*', rep, s, flags=re.S)
    if n:
        open(f, 'w', encoding='utf-8').write(s2); tot += n
        print('sitemap clean:', os.path.basename(f), '-', n)
print('sitemap clean total removed:', tot)
