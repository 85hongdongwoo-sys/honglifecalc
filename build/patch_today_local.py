"""Date fields defaulting to 'today' (g.js renderer: /g.js, /ko/g.js and the ar/fr/ru/zh ports) used the UTC date
(new Date().toISOString()). East of UTC — e.g. Saudi Arabia 00:00–03:00, Korea/Japan 00:00–09:00 — 'today' was
yesterday, so ages, day counts and 'days to birthday' were off by one. Uses the visitor's local date (2026-12-07).
Idempotent — run at deploy after overlay. Usage: python3 build/patch_today_local.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "const today=new Date().toISOString().slice(0,10);"
NEW = "const today=(t=>new Date(t-t.getTimezoneOffset()*6e4).toISOString().slice(0,10))(new Date());"
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(('.html', '.js')):
            continue
        p = os.path.join(d, f)
        try:
            s = open(p, encoding='utf-8').read()
        except Exception:
            continue
        if OLD not in s:
            continue
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('today = local date fixed', n)
