"""중고거래(resale profit) 계산기: '처음 산 가격'을 0(건너뛰기)으로 두면 '한 달 사용 비용'이 (0 − 남는 돈) ÷ 개월로
마이너스 금액이 나오던 버그를 고친다 — 배포 때 실행 (2026-12-14). calc()·hlSteps() 두 곳의
mu>0?(bp-net5)/mu:NaN 을 bp>0&&mu>0?(bp-net5)/mu:NaN 로 바꾼다. 멱등.
대상(원본 기준): /en/biz/resale-profit-calculator.html (ko 는 overlay 에 이미 반영, 여기서는 건너뜀).
Usage: python3 build/patch_resale_monthly.py _site"""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
PAT = re.compile(r'(?<!bp>0&&)mu>0\?\(bp-net5\)/mu:NaN')
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if 'bp-net5' not in s:
                continue
            t = PAT.sub('bp>0&&mu>0?(bp-net5)/mu:NaN', s)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('resale monthly-cost fix', n)
