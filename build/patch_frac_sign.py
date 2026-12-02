"""분수 계산기(21개 언어): 분모나 분자에 마이너스를 넣으면 부호가 사라지던 오류를 고친다 — 배포 때 실행 (2026-12-02).
예) 1 1/(-2) → 원래 1/2, 2 (-1)/4 → 원래 9/4. 이제 정수 칸이 음수이거나 분수 부분(분자÷분모)이 음수면 음수로 계산한다
(1 1/(-2) = -3/2, 2 (-1)/4 = -9/4, -2 (-1)/4 = -9/4, (-1)/(-2) = 1/2). 마이너스가 없거나 정수 칸에만 있는 보통 경우는 결과가 같다.
Usage: python3 build/patch_frac_sign.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "function rd(el){const w=BI(el.querySelector('.w').value),n=BI(el.querySelector('.n').value||'0'),dv=el.querySelector('.d').value.trim();const d=dv===''?1n:BI(dv);if(d==0n)throw 1;const neg=w<0n||(w==0n&&String(el.querySelector('.w').value).trim().startsWith('-'));const aw=w<0n?-w:w;let nn=aw*d+(n<0n?-n:n);if(neg||(w==0n&&n<0n))nn=-nn;return red(nn,d)}"
NEW = "function rd(el){const sv=c=>String(el.querySelector(c).value).trim().replace(/−/g,'-'),ws=sv('.w'),ns=sv('.n'),ds=sv('.d');const w=BI(ws),n=BI(ns||'0'),d=ds===''?1n:BI(ds);if(d==0n)throw 1;const ab=x=>x<0n?-x:x,ad=ab(d);let nn=ab(w)*ad+ab(n);if(ws.startsWith('-')||(ns.startsWith('-')!=ds.startsWith('-')))nn=-nn;return red(nn,ad)}"
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('fraction sign fixed', n)
