"""Adds a hreflang cluster linking the global hub (/) and every country hub (/us/, /uk/, ...).
Runs in the deploy workflow after the site bundle is unpacked into _site/."""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
B = 'https://honglifecalc.com/'
REG = {'arg': 'AR', 'uk': 'GB'}
LANG_DIRS = {'ko', 'en', 'zh', 'hi', 'ar', 'fr', 'pt', 'ru', 'es', 'id'}
# 2026-12-24: /hk/ 는 /tw/ 로 이동하는 쪽이라 나라 허브 묶음(zh-HK)에서 뺀다 (이동 쪽 자체는 그대로 둠)
SKIP_HUBS = {'hk'}
hubs = []
for d in sorted(os.listdir(root)):
    p = os.path.join(root, d, 'index.html')
    if d in LANG_DIRS or d in SKIP_HUBS or not (len(d) in (2, 3) and os.path.isfile(p)):
        continue
    m = re.search(r'<html[^>]*\blang="([^"]+)"', open(p, encoding='utf-8').read(1500))
    if not m:
        continue
    hubs.append((d, m.group(1).split('-')[0] + '-' + REG.get(d, d.upper())))
tags = ''.join(f'<link rel="alternate" hreflang="{t}" href="{B}{d}/">' for d, t in hubs)
tags += f'<link rel="alternate" hreflang="x-default" href="{B}">'
n = 0
for d in [''] + [h[0] for h in hubs]:
    p = os.path.join(root, d, 'index.html')
    s = open(p, encoding='utf-8').read()
    if 'data-hubset' in s:
        continue
    # 2026-11-28: 원본에 미리 박혀 있던 엉킨 언어 연결(영어→/en/iq/, 독일어→/at/ 등, x-default 중복)을 지우고 나라 허브 묶음만 남긴다
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*', '', s)
    s2 = s.replace('</head>', f'<meta name="hl-hubs" data-hubset="1">{tags}</head>', 1)
    if s2 != s:
        open(p, 'w', encoding='utf-8').write(s2); n += 1
print('hreflang hubs:', len(hubs), 'pages patched:', n)

# 2026-12-24: /hk/ 로 가는 hreflang 정리 — 사용자 결정: /hk/ 는 /tw/ 로 이동하는 그대로 두고, 다른 쪽에서 /hk/ 를 가리키는 언어 연결만 없앤다.
#  - /hk/index.html: 이동 쪽이므로 언어 연결(hreflang)을 모두 뺀다 (이동·noindex·canonical 은 그대로)
#  - 다른 쪽: zh-HK → /hk/ 연결은 지우고, 그 밖의 언어(zh-Hant 등) → /hk/ 연결과 언어 단추 링크는 같은 주소의 /tw/ 쪽이 있으면 /tw/ 로, 없으면 지운다
HK_ALT = re.compile(r'<link rel="alternate" hreflang="([^"]+)" href="https://honglifecalc\.com/hk/([^"]*)">\s*')
HK_A = re.compile(r'href="/hk/([^"]*)"')
def _tw(path):
    q = path or 'index.html'
    if q.endswith('/'):
        q += 'index.html'
    return os.path.isfile(os.path.join(root, 'tw', q))
hk_home = os.path.join(root, 'hk', 'index.html')
nh = 0
if os.path.isfile(hk_home):
    s = open(hk_home, encoding='utf-8').read()
    s2 = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*', '', s)
    if s2 != s:
        open(hk_home, 'w', encoding='utf-8').write(s2); nh += 1
for dp, dns, fns in os.walk(root):
    rel = os.path.relpath(dp, root)
    if rel == 'hk' or rel.startswith('hk' + os.sep):
        dns[:] = []
        continue
    for fn in fns:
        if not fn.endswith('.html'):
            continue
        fp = os.path.join(dp, fn)
        s = open(fp, encoding='utf-8', errors='surrogateescape').read()
        if '/hk/' not in s:
            continue
        def alt(m):
            lang, path = m.group(1), m.group(2)
            if lang.lower() == 'zh-hk' or not _tw(path):
                return ''
            return m.group(0).replace('https://honglifecalc.com/hk/', 'https://honglifecalc.com/tw/')
        s2 = HK_ALT.sub(alt, s)
        s2 = HK_A.sub(lambda m: 'href="/tw/%s"' % m.group(1) if _tw(m.group(1)) else m.group(0), s2)
        if s2 != s:
            open(fp, 'w', encoding='utf-8', errors='surrogateescape').write(s2); nh += 1
print('hk hreflang cleanup: pages changed:', nh)
