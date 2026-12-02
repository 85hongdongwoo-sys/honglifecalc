"""소수점이 쉼표인 나라 페이지: '2,098'처럼 쉼표 뒤 숫자가 3개면 천 단위로 읽어 2098이 되던 입력 오류 고치기 — 배포 때 실행 (2026-11-29).
대상: 공통 num() 함수를 쓰고 그 페이지의 소수점 기호가 쉼표인(템플릿 안 (","===',') 페이지. 이 언어들은 쉼표를 천 단위로 쓰지 않으므로
쉼표는 항상 소수점으로 읽는다 (예: 프랑스 연료값 2,098 €/L, 독일 1,250 → 1.25). 마침표만 있는 '1.250'은 기존대로 천 단위.
2026-12-02: 영어 페이지(<html lang="en-…">, 예: /se/salary-after-tax-calculator.html)는 기본값을 '40,000'처럼 쉼표 천 단위로 써서
이 패치가 40으로 읽게 만들었다 → 영어 페이지는 건너뛴다 (no·tr·se·dk·za 영어 페이지 27개).
현지어 페이지(sv·da·nb·tr 등) 19개도 기본값이 '40,000'이라 40으로 계산됐다 → 입력 기본값의 쉼표 천 단위를
그 나라 표기(공백, 튀르키예는 마침표)로 바꾼다 (sv·da·nb·tr 페이지만 — 프랑스 2,098 같은 소수 기본값은 그대로): 40,000 → '40 000' / '40.000'.
Usage: python3 build/patch_num_comma.py _site"""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "s=(q.length===2&&q[1].length!==3)?q[0]+'.'+q[1]:q.join('')"
NEW = "s=(q.length===2&&(q[1].length!==3||\",\"===','))?q[0]+'.'+q[1]:q.join('')"
MARK = "(\",\"===','&&"
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if OLD in s and MARK in s and '<html lang="en' not in s[:3000]:
                sep = '.' if '<html lang="tr' in s[:3000] else ' '
                t = s.replace(OLD, NEW)
                if re.search(r'<html lang="(sv|da|nb|tr)', s[:3000]):
                    t = re.sub(r'(<input[^>]*?value=")(\d{1,3}(?:,\d{3})+)(")', lambda m: m.group(1) + m.group(2).replace(',', sep) + m.group(3), t)
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('decimal-comma input fix', n)
