"""Lønn etter skatt (NO): tiltakssonen (Finnmark/Nord-Troms) fikk 2,0 % trinnskatt på trinn 2 i stedet for 4,0 %, og
særskilt fradrag 45 000 kr (klasse 1) manglet. Skatteetaten, Forskuddsutskrivingen 2026 (sjekket 2026-12-14): trinn 2 = 4,0 %
for alle; trinn 3 er lik resten av landet fra 2024; særskilt fradrag 45 000 kr i alminnelig inntekt (ikke trygdeavgift/trinnskatt).
Den engelske tvillingen /no/salary-after-tax-calculator.html er rettet i overlay (build/pages/no_salary_after_tax_en.py).
Idempotent. Usage: python3 build/patch_no_tiltakssone.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = [('[725050,fm?.02:.04]', '[725050,.04]'), ('ai=Math.max(0,g-md-pf),', 'ai=Math.max(0,g-md-pf-(fm?45000:0)),')]
n = 0
for d, _, fs in os.walk(os.path.join(root, 'no')):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(d, f); s = open(p, encoding='utf-8').read(); t = s
            if 'fm?.02:.04' not in s:
                continue
            for a, b in FIX:
                t = t.replace(a, b)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('no tiltakssone fixed', n)
