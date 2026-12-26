"""Basic calculator (keypad) pages: ⌫ after ± left a lone minus sign ("-5" → "-"), and the next = showed "—" (NaN)
and saved a broken line in the history. A lone "-" now becomes 0 (2026-12-07).
Pages: every page with the shared keypad script (21, e.g. /jp/calculator.html). Idempotent — run at deploy after overlay.
Usage: python3 build/patch_calc_bksp.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "else if(k=='⌫'){if(!fresh){cur=cur.length>1?cur.slice(0,-1):'0'}}"
NEW = "else if(k=='⌫'){if(!fresh){cur=cur.length>1?cur.slice(0,-1):'0';if(cur=='-'||cur=='-0')cur='0'}}"
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if OLD not in s:
            continue
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW, 1)); n += 1
print('calculator backspace minus fixed', n)
