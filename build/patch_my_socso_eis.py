"""Malaysia income tax pages: SOCSO relief (RM350) must cover SOCSO + EIS contributions, and employee SOCSO / EIS are
capped at the official maximum RM29.75 / RM11.90 a month — run at deploy time (2026-12-11).
Original: relief = min(SOCSO, 350) only, contributions 0.5% / 0.2% x min(wage, 6000) (= RM30.00 / RM12.00 at the ceiling).
Sources (checked 2026-12-11): hasil.gov.my/individu/pelepasan-cukai/ (TT 2025: PERKESO relief RM350 for contributions under
Akta 4 or Akta 800 SIP 2017); perkeso.gov.my 2025-BOOKLET_PERKESO_BM.pdf (max employee RM29.75 Act 4, RM11.90 EIS,
wage ceiling RM6,000).
/my/kalkulator-cukai-pendapatan.html already has the fix through overlay (build/pages/my_cukai_pendapatan.py);
this patch covers /my/income-tax-calculator.html (and any other /my/ page with the same code).
Usage: python3 build/patch_my_socso_eis.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD1 = 'so=Math.min(m,6000)*.005*12,eis=Math.min(m,6000)*.002*12,'
NEW1 = 'so=Math.min(m*.005,29.75)*12,eis=Math.min(m*.002,11.9)*12,'
OLD2 = '-Math.min(epf,4000)-Math.min(so,350)-'
NEW2 = '-Math.min(epf,4000)-Math.min(so+eis,350)-'
n = 0
for dp, dn, fn in os.walk(os.path.join(root, 'my')):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if OLD1 in s and OLD2 in s:
                s = s.replace(OLD1, NEW1).replace(OLD2, NEW2)
                open(p, 'w', encoding='utf-8').write(s); n += 1
print('my SOCSO+EIS relief fixed', n)
