"""대만 퍼센트 계산기: 'B 的 A%' 입력줄과 결과 라벨이 '15% 的 200'(=15%의 200)으로 거꾸로 읽히던 것을 '200 的 15%'로 고친다 — 배포 때 실행 (2026-12-08).
일본어판(/jp/percentage-calculator.html)도 같은 오류였고 overlay에서 고쳤다. 계산값(200×15÷100=30)은 원래부터 맞았다.
Usage: python3 build/patch_tw_pct_order.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
p = os.path.join(root, 'tw', 'percentage-calculator.html')
FIX = [('<div class="row2"><input id="a1" inputmode="decimal" value="15"><span>%</span><span>的</span><input id="b1" inputmode="decimal" value="200"></div>',
        '<div class="row2"><input id="b1" inputmode="decimal" value="200"><span>的</span><input id="a1" inputmode="decimal" value="15"><span>%</span></div>'),
       ("r.push([F(a1)+'% '+L.of+' '+F(b1),", "r.push([F(b1)+' '+L.of+' '+F(a1)+'%',")]
n = 0
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    for a, b in FIX:
        if a in s:
            s = s.replace(a, b, 1); n += 1
    open(p, 'w', encoding='utf-8').write(s)
print('tw percentage order fixed', n)
