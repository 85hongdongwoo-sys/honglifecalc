"""소수점이 쉼표인 언어(de·nl·pl·fr·it·es·pt·ru·tr·id·vi·sv·da·nb 등)의 계산기 페이지에서 '1.250.000'처럼 마침표가 2개 이상인
천 단위 입력을 1.25 로 읽던 오류 고치기 — 배포 때 실행 (2026-12-06).
공통 P() 입력 함수에서 쉼표가 없고 마침표가 2개 이상이면 마침표를 모두 천 단위 구분으로 보고 지운다 (1.250.000 → 1250000).
마침표가 하나뿐인 '2.125'는 계산기 자판의 소수점 입력이라 그대로 둔다. 소수점이 마침표인 언어(en·hi·ms·zh·ja·ko·ar)는 바뀌지 않는다.
patch_p_comma.py 다음에 실행. Usage: python3 build/patch_p_dots.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "s.replace(/,/g,'')}const v=parseFloat(s);return isFinite(v)?v:NaN}"
NEW = ("s.replace(/,/g,'')}else if((s.match(/\\./g)||[]).length>1&&(1.5).toLocaleString(LANG).includes(','))s=s.replace(/\\./g,'');"
       "const v=parseFloat(s);return isFinite(v)?v:NaN}")
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s and 'LANG' in s:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('P() multi-dot thousands fixed', n)
