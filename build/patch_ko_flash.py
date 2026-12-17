"""한국어 허브(/ko/index.html) 첫 배너 시즌 교체 — 배포 때 실행.
수능(11월 19일)이 끝나서 1번 슬라이드를 연말정산으로 바꾼다(2026-12-18: 도구 사이트 링크 금지 → 계산기 사이트 안 연말정산 환급·가이드)."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
p = os.path.join(root, 'ko', 'index.html')
h = open(p, encoding='utf-8').read()
i = h.find('시험장 시간 그대로')
if i < 0:
    sys.exit(0)
a = h.rfind('<div class="fs', 0, i)
b = h.find('<div class="fs', i)
old = h[a:b]
head = old[:old.find('>') + 1]          # keep the slide wrapper (class on / aria-label)
mini = old[old.find('<div class="mini">'):]
new = (head + '<div><span class="k">🧾 시즌 · 연말정산</span>'
       '<h2>2026년 연말정산, 1월 15일 간소화 오픈<br><em>환급 미리보기 · 공제 가이드</em></h2>'
       '<p>12월 31일 전에 카드·연금저축·기부금을 정리하면 환급이 달라져요. 내 월급으로 환급액을 미리 계산해 보세요.</p>'
       '<a class="cta" href="/ko/yet.html">연말정산 환급 미리보기 →</a>'
       '<a class="cta2" href="/ko/yearend/">연말정산 가이드</a></div>'
       '<div class="vis" aria-hidden="true"><div class="orb"></div><div class="glass" style="background:linear-gradient(160deg,#1E3A8A,#4338CA)!important">'
       '<span class="ic">🧾</span><span class="lb">2026 연말정산</span><span class="num" data-n="1월 15일">1월 15일</span>' + mini)
assert '<div class="mini">' in old and old.count('<div class="fs') == 1
h = h[:a] + new + h[b:]
open(p, 'w', encoding='utf-8').write(h)
print('ko flash: 수능 → 연말정산 (계산기 사이트 안 링크)')
