"""다른 사이트(도구·내시간에·아트트립)의 사이트맵 페이지를 내려받아 유사도 측정용 폴더로 만든다.
사용: python3 build/sim/mirror.py https://naesigane.co.kr out_dir"""
import concurrent.futures as cf, os, re, sys, urllib.request
base, out = sys.argv[1].rstrip('/'), sys.argv[2]
UA = {'User-Agent': 'Mozilla/5.0 (compatible; HongLifeSimCheck/1.0)'}
def get(u):
    for t in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'ignore')
        except Exception:
            pass
    return ''
def sitemap_urls(u, d=0):
    t = get(u)
    locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', t)
    if '<sitemapindex' in t and d < 2:
        r = []
        for l in locs: r += sitemap_urls(l, d + 1)
        return r
    return locs
robots = get(base + '/robots.txt')
sms = [l.split(':', 1)[1].strip() for l in robots.splitlines() if l.lower().startswith('sitemap:')] or [base + '/sitemap.xml']
urls = []
for sm in sms:
    if 'image' in sm: continue
    urls += sitemap_urls(sm)
urls = [u for u in dict.fromkeys(urls) if u.startswith(base)]
print('urls', len(urls))
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'sitemap.xml'), 'w').write('<urlset>' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
def save(u):
    rel = u[len(base):].split('#')[0].split('?')[0].lstrip('/')
    if rel == '' or rel.endswith('/'): rel += 'index.html'
    elif not os.path.splitext(rel)[1]: rel += '.html'
    fp = os.path.join(out, rel)
    h = get(u)
    if not h: return 0
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(h); return 1
with cf.ThreadPoolExecutor(16) as ex:
    n = sum(ex.map(save, urls))
print('saved', n)
