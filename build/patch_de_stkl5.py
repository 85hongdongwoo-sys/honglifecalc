"""독일 순수입 계산기: 세금 등급 V(Steuerklasse V)를 등급 I처럼 계산하던 오류를 고친다 — 배포 때 실행 (2026-12-02).
원본 netto()는 kl==='5'일 때도 TX.est(zve)(등급 I 세율표)를 써서 V 등급 근로소득세를 크게 낮게 보여 줬다.
고친 계산: § 39b Abs. 2 Satz 7 EStG / BMF Programmablaufplan 2026의 MST5-6·UP5-6
 (2 × (Tarif(1,25 × zvE) − Tarif(0,75 × zvE)), 최소 14 %, W1STKL5 14.071 €, W2STKL5 34.939 €, W3STKL5 222.260 €; 42 %/45 %).
근거: BMF-Schreiben 12.11.2025, PAP 2026 Anlage 1 — 2026-12-02 확인.
대상: de/gehaltserhoehung-rechner, weihnachtsgeld-netto-rechner, teilzeit-rechner, arbeitslosengeld-rechner (같은 코드).
Usage: python3 build/patch_de_stkl5.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
ANCHOR = 'const T=window.DE2026,TX=window.DETax;'
FN = ('function st56(x){x=Math.floor(Math.max(0,x));const W1=14071,W2=34939,W3=222260;'
      'const up=z=>Math.max(2*(TX.est(z*1.25)-TX.est(z*.75)),Math.floor(z*.14));'
      'if(x>W2){let s=up(W2);return x>W3?Math.floor(s+(W3-W2)*.42+(x-W3)*.45):Math.floor(s+(x-W2)*.42)}'
      'let s=up(x);if(x>W1){const h=Math.floor(up(W1)+(x-W1)*.42);if(h<s)s=h}return s}')
REPL = [("const lst=kl==='3'?TX.estSplit(Math.max(0,zve)):TX.est(zve)",
         "const lst=kl==='3'?TX.estSplit(Math.max(0,zve)):kl==='5'?st56(zve):TX.est(zve)"),
        ("lst=kl==='3'?TX.estSplit(zve):TX.est(zve)",
         "lst=kl==='3'?TX.estSplit(zve):kl==='5'?st56(zve):TX.est(zve)")]
n = 0
d = os.path.join(root, 'de')
for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
    if not f.endswith('.html'):
        continue
    p = os.path.join(d, f)
    s = open(p, encoding='utf-8').read()
    if 'function st56(' in s or ANCHOR not in s or '>V (Näherung)<' not in s:
        continue
    t = s
    for a, b in REPL:
        t = t.replace(a, b)
    if t != s:
        t = t.replace(ANCHOR, ANCHOR + FN, 1).replace('>V (Näherung)<', '>V<')
        open(p, 'w', encoding='utf-8').write(t); n += 1
print('de Steuerklasse V fixed', n)
