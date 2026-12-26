#!/usr/bin/env python3
"""계산기 사이트 공무원 3쪽(/ko/gw-*.html): 3.9%는 봉급 인상률임을 표시하고 연금은 물가 기준임을 안내,
링크 정리(patch_cutlinks) 때 빠진 위쪽 단추 3개(실수령액·초과근무수당·공무원연금)를 되살림 (2026-12-26)."""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
T = [('gw-pay', 'pay', '실수령액'), ('gw-overtime', 'ot', '초과근무수당'), ('gw-pension', 'pen', '공무원연금')]
N = '물가 반영, 휴직, 연금소득세는 반영하지 않았어요.'
Q = "['2027년 공무원연금은 3.9% 오르나요?','아니요. 3.9%는 일하고 있는 공무원의 봉급 인상률이에요. 받고 있는 연금은 2026년 전국소비자물가 상승률만큼 오르고, 연간 물가가 발표되면 정해져 2027년 1월 연금부터 적용돼요.'],"
for f, _, _ in T:
    p = '%s/ko/%s.html' % (root, f)
    if not os.path.exists(p):
        print('patch_gw_label: 없음', p); continue
    s = open(p, encoding='utf-8').read()
    if '2027 봉급 인상률' in s:
        continue
    n = s.replace('2027 인상률 3.9% (예산안) · 10/31 확인', '2027 봉급 인상률 3.9% (예산안)').replace('2027 인상률 (%)', '2027 봉급 인상률 (%)')
    n = n.replace(N, N + ' 위쪽의 3.9%는 재직자 봉급 인상률이에요. 이미 받는 연금은 전년도 소비자물가 상승률만큼 매년 1월에 올라요.')
    m = re.search(r"pen:\{h:.*?f:\[", n, re.S)
    if m:
        n = n[:m.end()] + Q + n[m.end():]
    nav = '<nav class="tabs" aria-label="공무원 계산기"><div class="row">%s</div></nav>' % ''.join(
        '<a href="%s.html" data-t="%s"%s>%s</a>' % (a, t, ' aria-current="page"' if a == f else '', x) for a, t, x in T)
    n, k = re.subn(r'<nav class="tabs" aria-label="공무원 계산기">.*?</nav>', nav, n, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(n)
    print('patch_gw_label:', f, '표시', n.count('봉급 인상률'), '문답', bool(m), '단추', k)
