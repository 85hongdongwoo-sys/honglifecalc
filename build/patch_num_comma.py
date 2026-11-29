"""소수점이 쉼표인 나라 페이지: '2,098'처럼 쉼표 뒤 숫자가 3개면 천 단위로 읽어 2098이 되던 입력 오류 고치기 — 배포 때 실행 (2026-11-29).
대상: 공통 num() 함수를 쓰고 그 페이지의 소수점 기호가 쉼표인(템플릿 안 (","===',') 페이지. 이 언어들은 쉼표를 천 단위로 쓰지 않으므로
쉼표는 항상 소수점으로 읽는다 (예: 프랑스 연료값 2,098 €/L, 독일 1,250 → 1.25). 마침표만 있는 '1.250'은 기존대로 천 단위.
Usage: python3 build/patch_num_comma.py _site"""
import os, sys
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
            if OLD in s and MARK in s:
                open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('decimal-comma input fix', n)
