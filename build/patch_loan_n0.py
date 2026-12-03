"""Loan-payment calculators: a term of 0 months gave "£∞"/"∞ €" (division by zero in the annuity formula).
Adds a guard so a term under 1 month shows a prompt instead (2026-12-03). Same fix as the enriched /uk/loan-calculator.html.
Pages: /de/kreditrechner.html, /uk/pcp-car-finance-calculator.html. Idempotent — run at deploy after overlay is copied.
Usage: python3 build/patch_loan_n0.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = {
    'de/kreditrechner.html': ("function calc(){const i=Math.pow(1+num('r')/100,1/12)-1,n=num('n'),k=num('k')",
                              "function calc(){if(num('n')<1)return big('Monatsrate','–','Laufzeit von mindestens 1 Monat eingeben');const i=Math.pow(1+num('r')/100,1/12)-1,n=num('n'),k=num('k')"),
    'uk/pcp-car-finance-calculator.html': ("function calc(){const L=num('p')-num('d'),G=num('g'),i=Math.pow(1+num('r')/100,1/12)-1",
                                           "function calc(){if(num('n')<1)return big('PCP monthly','–','Enter a term of at least 1 month');const L=num('p')-num('d'),G=num('g'),i=Math.pow(1+num('r')/100,1/12)-1"),
}
n = 0
for rel, (old, new) in FIX.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if new not in s and old in s:
        open(p, 'w', encoding='utf-8').write(s.replace(old, new, 1)); n += 1
print('loan n=0 guard added', n)
