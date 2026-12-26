"""Rent-vs-buy calculators: the 25-year mortgage payment kept running after month 300, so for stays longer than
25 years the buyer "paid" a loan that was already repaid and the renter invested that money too (renter overstated).
Stops the payment (and the loan balance) after the 300th month (2026-12-04). Same fix as the enriched
/uk/rent-vs-buy-calculator.html. Pages: 28 with the shared code. Idempotent — run at deploy after overlay.
Usage: python3 build/patch_rvb_term.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "for(let k=0;k<num('yrs')*12;k++){bal=bal*(1+i)-pay;const own=home*num('own')/1200;port=port*(1+ri)+(pay+own-rent);"
NEW = "for(let k=0;k<num('yrs')*12;k++){const pk=k<300?pay:0;bal=k<300?bal*(1+i)-pay:0;const own=home*num('own')/1200;port=port*(1+ri)+(pk+own-rent);"
# Hindi page (/hi/rent-vs-buy-calculator.html): same bug with a fixed 20-year EMI (n=20*12). Added 2026-12-10.
OLD2 = "bal=bal*(1+i)-e;inv=inv*(1+mi)+(e-rent);"
NEW2 = "const ek=m<n?e:0;bal=m<n?bal*(1+i)-e:0;inv=inv*(1+mi)+(ek-rent);"
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(d, f)
            s = open(p, encoding='utf-8').read()
            t = s.replace(OLD, NEW)
            if OLD2 in t and 'n=20*12' in t:
                t = t.replace(OLD2, NEW2)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('rent-vs-buy mortgage term fixed', n)
