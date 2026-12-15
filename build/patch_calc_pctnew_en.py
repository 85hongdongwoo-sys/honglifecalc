"""Basic calculator (keypad) pages: after the % key (50 % -> 0.5) a following digit was appended to the
percentage result (50 % 3 -> 0.53) instead of starting a new number, as phone calculators do. Now a digit
or the decimal point after % starts a new entry; operators and = still use the % result (2026-12-15).
Pages: every page with the shared keypad script (e.g. /en/calculator.html). Idempotent - run at deploy after overlay.
Usage: python3 build/patch_calc_pctnew_en.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
R = [("function press(k){", "var pctd=false;function press(k){const wp=pctd;pctd=false;"),
     ("if(/^[0-9]$/.test(k)){cur=fresh||cur=='0'?k:cur+k;fresh=false}", "if(/^[0-9]$/.test(k)){cur=fresh||wp||cur=='0'?k:cur+k;fresh=false}"),
     ("else if(k=='.'){if(fresh){cur='0.';fresh=false}", "else if(k=='.'){if(fresh||wp){cur='0.';fresh=false}"),
     ("cur=String(+val.toPrecision(12));fresh=false}", "cur=String(+val.toPrecision(12));fresh=false;pctd=true}")]
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if 'var pctd=false;' in s or not all(s.count(a) == 1 for a, _ in R):
            continue
        for a, b in R:
            s = s.replace(a, b, 1)
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('calculator % then digit fixed', n)
