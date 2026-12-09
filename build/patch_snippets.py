#!/usr/bin/env python3
"""검색 결과 제목·설명 일괄 적용 (2026-12-10, 사용자 지시: 노출은 많은데 클릭이 적은 문제).
build/snippets.json {경로: {"t","d"}} 을 title·meta description·og·twitter 에 넣는다.
규칙: 그 나라 말로, 검색어(연금·세금 같은 주제어) 먼저, 제목 짧게(라틴 60자·한중일 32자),
설명은 답을 다 주지 않고 '내 숫자로 확인'하게. 페이지에 없는 숫자는 넣지 않는다.
build/patch_titles.py 의 T(개별 손질)가 있으면 그것이 우선. patch_deep.py 뒤에 실행해야 덮어써지지 않는다.
Usage: python3 build/patch_snippets.py _site"""
import html, json, os, re, sys, importlib.util
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, 'snippets.json'), encoding='utf-8'))
try:
    src = open(os.path.join(HERE, 'patch_titles.py'), encoding='utf-8').read()
    m = re.search(r'\nT = (\{.*?\n\})\n', src, re.S)
    for k, (t, d) in eval(m.group(1)).items():
        S[k] = {'t': t, 'd': d}
except Exception as e:
    print('patch_titles T not loaded:', e)
E = lambda s: html.escape(s, quote=True)
n = 0
for u, v in S.items():
    p = os.path.join(root, u + ('index.html' if (u == '' or u.endswith('/')) else ''))
    if not os.path.isfile(p):
        continue
    s = open(p, encoding='utf-8').read()
    o = s
    t, d = v['t'], v['d']
    s = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % E(t), s, count=1, flags=re.S)
    for pat, val in ((r'(<meta name="description" content=")[^"]*', d),
                     (r'(<meta property="og:title" content=")[^"]*', t),
                     (r'(<meta property="og:description" content=")[^"]*', d),
                     (r'(<meta name="twitter:title" content=")[^"]*', t),
                     (r'(<meta name="twitter:description" content=")[^"]*', d)):
        s = re.sub(pat, lambda m: m.group(1) + E(val), s, count=1)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
print('snippets patched:', n, '/', len(S))
