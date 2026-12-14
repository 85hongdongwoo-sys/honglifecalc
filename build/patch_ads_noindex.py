"""검색 제외 페이지에서 애드센스 광고 코드 빼기 — 배포 맨 끝에 실행 (2026-12-15, 애드센스 심사 대비).

검색 제외(robots 또는 googlebot noindex) 페이지와 이동 안내 페이지에서
adsbygoogle.js 스크립트, <ins class="adsbygoogle">, (adsbygoogle=…).push({}) 를 지운다.
광고는 검색에 열린(내용을 갖춘) 페이지에만 남는다. ads.txt·첫 화면 광고 코드는 그대로라 사이트 확인에는 영향 없음.
승인 뒤 한국어(네이버 전용 googlebot noindex) 페이지에 광고를 다시 켜려면 KO_NAVER_ADS=True.
Usage: python3 build/patch_ads_noindex.py _site"""
import os, re, sys
import multiprocessing
Pool = multiprocessing.get_context("fork").Pool

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
KO_NAVER_ADS = False
ROB = re.compile(r'<meta name="robots" content="[^"]*noindex', re.I)
GB = re.compile(r'<meta name="googlebot" content="[^"]*noindex', re.I)
SCR = re.compile(r'<script\b[^>]*pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^>]*>\s*</script>', re.I)
INS = re.compile(r'<ins\b[^>]*class="adsbygoogle[^"]*"[^>]*>.*?</ins>', re.S | re.I)
PUSH = re.compile(r'<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);?\s*</script>', re.I)


def work(p):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception:
        return 0
    if 'adsbygoogle' not in s:
        return 0
    hide = bool(ROB.search(s)) or '<!--hl:moved-->' in s or (bool(GB.search(s)) and not KO_NAVER_ADS)
    if not hide:
        return 0
    t = PUSH.sub('', INS.sub('', SCR.sub('', s)))
    if t != s:
        open(p, 'w', encoding='utf-8').write(t)
        return 1
    return 0


files = [os.path.join(d, f) for d, _, fn in os.walk(root) for f in fn if f.endswith('.html')]
with Pool(8) as P:
    n = sum(P.map(work, files, chunksize=300))
print('ads removed from noindex pages:', n)
