"""세율 표시 소수 찌꺼기 고치기 — 배포 때 실행 (2026-12-08).
계산 결과의 세율 이름표를 (r*100)+'%' 로 만들던 페이지에서 7·14·28% 같은 세율을 넣으면
'7.000000000000001%', '14.000000000000002%'로 보였다. → (+(r*100).toFixed(6))+'%' 로 바꿔 '7%', '14%'.
대상: /ar/vat-calculator.html, /vn/thue-gtgt.html, /tw/business-tax-vat-calculator.html,
/tw/deed-tax-calculator.html, /zh/deed-tax-calculator.html (계산식은 그대로).
Usage: python3 build/patch_pct_label.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD, NEW = "(r*100)+'%'", "(+(r*100).toFixed(6))+'%'"
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('rate label float fixed', n)
