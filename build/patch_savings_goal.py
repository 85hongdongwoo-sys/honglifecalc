"""Savings-goal calculators (all countries): fix the shared calc() — run at deploy (2026-12-03).
1) n = years × 12 was not rounded, so 1.3 years gave 15.6 "months" and a wrong monthly amount;
   0 years divided by zero (Infinity / NaN). Now n = max(1, round(years × 12)).
2) When current savings already grow past the goal, "interest" showed goal − savings instead of the
   interest actually earned. Now it shows C × (1+i)^n − C in that case.
Pages already rewritten in overlay/ (uk, ie, au, fr, nl, tw ...) no longer contain the old line and are skipped.
Idempotent. Usage: python3 build/patch_savings_goal.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD1 = "n=num('y')*12,g=Math.pow(1+i,n),need=Math.max(0,i?(T-C*g)*i/(g-1):(T-C)/n);"
NEW1 = "n=Math.max(1,Math.round(num('y')*12)),g=Math.pow(1+i,n),need=Math.max(0,i?(T-C*g)*i/(g-1):(T-C)/n);"
OLD2 = "[O.int,mf(Math.max(0,T-C-need*n)),'pos']"
NEW2 = "[O.int,mf(Math.max(0,(need?T:C*g)-C-need*n)),'pos']"
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if OLD1 not in s:
            continue
        t = s.replace(OLD1, NEW1).replace(OLD2, NEW2)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
print('savings-goal calc fixed', n)
