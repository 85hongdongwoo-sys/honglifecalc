"""스웨덴 실수령액 계산기: 빠져 있던 공영방송 수신료(public service-avgift, 과세소득의 1 %, 2026년 상한 1.184 SEK)를 세금에 더한다 — 배포 때 실행 (2026-12-02).
근거: Skatteverket, Belopp och procent inkomstår 2026 / SKV 433 (2026) — 2026-12-02 확인.
대상: se/lon-efter-skatt-kalkylator, se/brutto-fran-netto-kalkylator (salary-after-tax-calculator는 overlay에서 이미 고침).
Usage: python3 build/patch_se_psavg.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'tax=Math.max(0,kom+stat-j-fr),net=f-tax;'
NEW = 'ps=Math.min(1184,Math.round(ti*.01)),tax=Math.max(0,kom+stat-j-fr)+ps,net=f-tax;'
ROWS = [("['Skattereduktion för arbetsinkomst',mf(fr),'pos']",
         "['Skattereduktion för arbetsinkomst',mf(fr),'pos'],['Public service-avgift (1 %)',mf(ps),'neg']")]
n = 0
d = os.path.join(root, 'se')
for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
    if not f.endswith('.html'):
        continue
    p = os.path.join(d, f)
    s = open(p, encoding='utf-8').read()
    if OLD not in s:
        continue
    t = s.replace(OLD, NEW)
    for a, b in ROWS:
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t); n += 1
print('se public service fee added', n)
