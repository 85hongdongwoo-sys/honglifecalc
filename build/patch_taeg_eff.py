"""빚 상환 계산기: 'TAEG'·'Effektiver Jahreszins'(실효 연이율)를 12로 나눠 월 이율로 쓰던 오류를 고친다 — 배포 때 실행 (2026-12-02).
TAEG/effektiver Jahreszins는 복리로 계산한 연 실효이율이라 월 이율 = (1 + 연이율)^(1/12) − 1 이다.
(14 %를 12로 나누면 실제로는 연 14,93 %로 계산돼 상환 기간·이자가 부풀려졌다.)
근거: 소비자신용 지침 2008/48/EC 부속서 I(현재가치 방정식, 기간은 연 단위·월 = 1/12년) — 2026-12-02 확인.
대상: be/fr 'calcul-remboursement-dette', pt 'calculadora-pagar-dividas', de/at/ch 'schuldenabbau-rechner' (같은 코드).
Usage: python3 build/patch_taeg_eff.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "i=num('a')/1200,p=num('p'),p24"
NEW = "i=Math.pow(1+num('a')/100,1/12)-1,p=num('p'),p24"
LABELS = ('<span>TAEG (%)</span><input id="a"', '<span>Effektiver Jahreszins (%)</span><input id="a"')
n = 0
for cc in ('be', 'fr', 'pt', 'de', 'at', 'ch'):
    d = os.path.join(root, cc)
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s and any(l in s for l in LABELS):
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('TAEG effective monthly rate fixed', n)
