"""첫 화면(/)을 미국 계산기 화면으로.

- 루트 index.html = /us/ 허브 내용 + 기존 첫 화면의 '나라별 계산기' 목록(#countries)
- 루트의 언어·나라 자동 이동 스크립트는 없어짐 (honglifecalc.com 은 항상 미국 화면)
- /us/ 는 / 로 넘기는 안내 페이지 (canonical /, meta refresh)
- 사이트 전체에서 /us/ 허브로 가는 링크·hreflang·구조화 데이터 주소를 / 로
- 사이트맵에서 /us/ 빼기
"""
import os
import re
import sys
from urllib.parse import urljoin

SITE = sys.argv[1] if len(sys.argv) > 1 else "_site"
ORIGIN = "https://honglifecalc.com"
US_HUB = ORIGIN + "/us/"
HUB_FORMS = {US_HUB, ORIGIN + "/us/index.html", ORIGIN + "/us"}

root_p = os.path.join(SITE, "index.html")
us_p = os.path.join(SITE, "us", "index.html")
root = open(root_p, encoding="utf-8").read()
us = open(us_p, encoding="utf-8").read()

# 1) 기존 첫 화면의 나라 목록 + 찾기 스크립트
countries = ""
s = root.find('<section class="card" id="countries">')
if s >= 0:
    e = root.find("</section>", s) + len("</section>")
    tail = root[e:]
    m = re.match(r"\s*<script>.*?</script>", tail, re.S)
    if m and 'getElementById("cq")' in m.group(0):
        e += m.end()
    countries = root[s:e]
    # 원본(pkg) 뒤에 새로 만든 나라: 그 나라 폴더가 있을 때만 카드 하나를 지정한 나라 카드 뒤에 넣음 (pe 2026-12-26)
    NEW_COUNTRIES = [  # (폴더, 이 나라 카드 뒤, 국기+이름, 설명, 찾기 낱말)
        ("pe", "cl", "🇵🇪 Perú", "Sueldo neto, CTS, gratificación, liquidación, AFP", "peru pe"),
    ]
    for cc_, after_, name_, desc_, kw_ in NEW_COUNTRIES:
        if f'href="/{cc_}/"' in countries or not os.path.isfile(os.path.join(SITE, cc_, "index.html")):
            continue
        i_ = countries.find(f'href="/{after_}/"')
        j_ = countries.find("</a>", i_) + 4
        if i_ >= 0 and j_ > 4:
            card_ = f'<a data-k="{(name_ + " " + desc_ + " " + kw_).lower()}" href="/{cc_}/"><b>{name_}</b><span>{desc_}</span></a>'
            countries = countries[:j_] + card_ + countries[j_:]

ATTR = re.compile(r'((?:href|src|action)\s*=\s*)(["\'])([^"\']*)\2', re.I)


def absolutize(html, base):
    """base 기준 상대 주소를 사이트 절대 경로로 (루트로 옮길 때)."""
    def fix(m):
        v = m.group(3)
        if not v or re.match(r"(?:[a-z][a-z0-9+.-]*:|/|#)", v, re.I):
            return m.group(0)
        full = urljoin(base, v)
        return m.group(1) + m.group(2) + full[len(ORIGIN):] + m.group(2)
    return ATTR.sub(fix, html)


def to_root(html, page_url):
    """/us/ 허브를 가리키는 모든 링크를 / 로."""
    def fix(m):
        v = m.group(3)
        if not v or v.startswith(("#", "mailto:", "javascript:", "data:")):
            return m.group(0)
        path, frag = (v.split("#", 1) + [""])[:2]
        full = urljoin(page_url, path) if path else None
        if full in HUB_FORMS:
            new = "/" + ("#" + frag if frag else "")
            if v.startswith("http"):
                new = ORIGIN + new
            return m.group(1) + m.group(2) + new + m.group(2)
        return m.group(0)
    html = ATTR.sub(fix, html)
    # 구조화 데이터·og:url 등 문자열 속 절대 주소
    html = re.sub(r'(["\'])https://honglifecalc\.com/us/(["\'])', r"\1https://honglifecalc.com/\2", html)
    # '/'를 한국어 사이트라고 적어 둔 옛 꼬리말 링크
    html = html.replace('href="/">홍라이프 (Korean)', 'href="/ko/">홍라이프 (Korean)')
    return html


# 2) 새 첫 화면
# 유사도 보류(hl-sim-hold)는 '/' 자신의 측정 결과를 따른다 — /us/ 허브의 보류 표시를 물려받지 않게
ROBM = re.compile(r'<meta\s+name=["\'](?:robots|googlebot|hl-sim-hold)["\'][^>]*>\s*', re.I)
root_held = 'name="hl-sim-hold"' in root
new_root = ROBM.sub('', absolutize(us, US_HUB))
if root_held:
    new_root = re.sub(r'(<head[^>]*>)', r'\1<meta name="robots" content="noindex,follow"><meta name="hl-sim-hold" content="1">', new_root, count=1)
if countries:
    i = new_root.rfind("</main>")
    if i < 0:
        i = new_root.rfind("<footer")
    if i < 0:
        i = new_root.rfind("</body>")
    new_root = new_root[:i] + countries + new_root[i:]

# 3) 사이트 전체 링크 바꾸기
changed = 0
for dp, dn, fn in os.walk(SITE):
    for f in fn:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, SITE).replace(os.sep, "/")
        if rel == "index.html":
            continue
        url = ORIGIN + "/" + (rel[:-10] if rel.endswith("index.html") else rel)
        try:
            t = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        n = to_root(t, url)
        if n != t:
            open(p, "w", encoding="utf-8").write(n)
            changed += 1
new_root = to_root(new_root, ORIGIN + "/")
open(root_p, "w", encoding="utf-8").write(new_root)

# 4) /us/ → / 안내 페이지
stub = (
    '<!doctype html><html lang="en-US"><head><meta charset="utf-8">'
    '<title>US Calculators – HongLife Calc</title>'
    '<link rel="canonical" href="https://honglifecalc.com/">'
    '<meta http-equiv="refresh" content="0; url=/">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<script>location.replace("/"+location.search+location.hash)</script>'
    '</head><body><p>US calculators moved to <a href="/">honglifecalc.com</a>.</p></body></html>\n'
)
open(us_p, "w", encoding="utf-8").write(stub)

# 5) 사이트맵에서 /us/ 빼기
sm_removed = 0
for f in os.listdir(SITE):
    if f.startswith("sitemap") and f.endswith(".xml"):
        p = os.path.join(SITE, f)
        t = open(p, encoding="utf-8").read()
        n, k = re.subn(r"\s*<url>\s*<loc>https://honglifecalc\.com/us/</loc>.*?</url>", "", t, flags=re.S)
        if k:
            open(p, "w", encoding="utf-8").write(n)
            sm_removed += k

# 6) '/' 가 보류가 아니면 사이트맵에 넣기
if not root_held:
    smp = os.path.join(SITE, "sitemap.xml")
    if os.path.isfile(smp):
        t = open(smp, encoding="utf-8").read()
        if "<loc>https://honglifecalc.com/</loc>" not in t and "</urlset>" in t:
            import datetime
            t = t.replace("</urlset>", "<url><loc>https://honglifecalc.com/</loc><lastmod>%s</lastmod></url>\n</urlset>" % datetime.date.today().isoformat(), 1)
            open(smp, "w", encoding="utf-8").write(t)

print(f"root=us: held {root_held} | countries {'kept' if countries else 'MISSING'} | pages relinked {changed} | sitemap /us/ removed {sm_removed}")
