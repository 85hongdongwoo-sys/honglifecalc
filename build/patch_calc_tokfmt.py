"""Basic calculator (keypad) pages: the expression line and history showed raw JS numbers ("1.5 + 2", "1234 × 1000")
while the result used local format ("7,5", "1.234.000"). In comma-decimal languages "1.5" reads as fifteen hundred.
Formats each number in the expression and history with the page's own F() (2026-12-04).
Pages: every page with the shared keypad script (21, e.g. /nl/calculator.html). Idempotent — run at deploy after overlay.
Usage: python3 build/patch_calc_tokfmt.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPL = [
    ("function show(){ex.textContent=tok.join(' ');",
     "const TF=a=>a.map(x=>'+−×÷'.includes(x)&&x.length==1?x:F(P(x))).join(' ');function show(){ex.textContent=TF(tok);"),
    ("h.unshift([t.join(' '),r])", "h.unshift([TF(t),r])"),
    ("ex.textContent=t.join(' ')+' ='", "ex.textContent=TF(t)+' ='"),
]
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if REPL[0][0] not in s or 'const TF=a=>' in s or 'const F=x=>' not in s:
            continue
        if not all(o in s for o, _ in REPL):
            continue
        for o, nw in REPL:
            s = s.replace(o, nw, 1)
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('calculator expression format fixed', n)
