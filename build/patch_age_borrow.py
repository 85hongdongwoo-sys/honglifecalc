"""나이 계산기: 날짜를 빌릴 때 '이전 달 일수'를 그냥 더해 음수 일수가 나오던 문제를 고친다 — 배포 때 실행 (2026-12-01).
예) 1월 31일생, 기준일 3월 1일(2026) → 원래 '1개월 -2일'. 이전 달에 생일 날짜가 없으면 그 달 마지막 날을
기준으로 남은 날을 세어 '1개월 1일'로 나오게 한다. 보통 경우(빌린 달에 생일 날짜가 있는 경우)는 결과가 같다.
대상: /g.js, /ko/g.js 와 이 계산식을 페이지 안에 가진 hi·pt·ru·fr·zh·ar 페이지, /ko/couple-dday.html.
Usage: python3 build/patch_age_borrow.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = [
    ('if(dd<0){ m--; dd+=new Date(d.getFullYear(), d.getMonth(), 0).getDate(); }',
     'if(dd<0){ m--; const _pm=new Date(d.getFullYear(), d.getMonth(), 0); dd=Math.round((d-new Date(_pm.getFullYear(), _pm.getMonth(), Math.min(b.getDate(), _pm.getDate())))/864e5); }'),
    ('if(dd<0){m--;dd+=new Date(d.getFullYear(),d.getMonth(),0).getDate();}',
     'if(dd<0){m--;const _pm=new Date(d.getFullYear(),d.getMonth(),0);dd=Math.round((d-new Date(_pm.getFullYear(),_pm.getMonth(),Math.min(b.getDate(),_pm.getDate())))/864e5);}'),
    ('if(dd<0){m--;dd+=new Date(d.getFullYear(),d.getMonth(),0).getDate()}',
     'if(dd<0){m--;const _pm=new Date(d.getFullYear(),d.getMonth(),0);dd=Math.round((d-new Date(_pm.getFullYear(),_pm.getMonth(),Math.min(b.getDate(),_pm.getDate())))/864e5)}'),
    ('if(d<0){m--;d+=new Date(t.getFullYear(),t.getMonth(),0).getDate()}',
     'if(d<0){m--;var _pm=new Date(t.getFullYear(),t.getMonth(),0);d=Math.round((t-new Date(_pm.getFullYear(),_pm.getMonth(),Math.min(s.getDate(),_pm.getDate())))/864e5)}'),
]
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith(('.html', '.js')):
            continue
        p = os.path.join(dp, f)
        try:
            s = open(p, encoding='utf-8').read()
        except Exception:
            continue
        t = s
        for a, b in FIX:
            t = t.replace(a, b)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
print('age day-borrow fixed', n)
