"""소수점이 쉼표인 언어(de·nl·pl·fr·it·es·pt·ru·tr·id·vi·sv·da·nb)의 계산기 페이지에서 '2,125'처럼 쉼표 뒤 숫자가 3개면
천 단위로 읽어 2125가 되던 입력 오류 고치기 — 배포 때 실행 (2026-12-05).
대상: 공통 P() 입력 함수를 쓰는 계산기·분수·공학용·제곱근·퍼센트 계산기 92페이지 (patch_num_comma.py 는 num() 함수용이라 이 함수는 빠져 있었다).
그 페이지 언어의 소수점이 쉼표면 쉼표 하나는 항상 소수점으로 읽는다 (독일어 2,125 → 2.125). 쉼표와 마침표가 함께 있으면 기존 규칙 그대로
(1.234,5 → 1234.5).
(마침표만 있는 '3.500'은 그대로 3.5 — 계산기 자판의 소수점 입력이 '2.125' 형태로 이 함수를 거치기 때문에 바꾸지 않는다.)
소수점이 마침표인 언어(en·hi·ms·zh·ja·ko·ar)는 바뀌지 않는다 (1,000 → 1000).
Usage: python3 build/patch_p_comma.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "const p=s.split(',');s=(p.length==2&&p[1].length!=3)?"
NEW = "const p=s.split(',');s=(p.length==2&&(p[1].length!=3||(1.5).toLocaleString(LANG).includes(',')))?"
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s and 'LANG' in s:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('P() decimal comma fixed', n)
