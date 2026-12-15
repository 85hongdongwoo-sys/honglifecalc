"""Keypad calculator (Taschenrechner, 21 basic keypad pages): decimal separator fixes for comma languages.
1) The decimal key was always labelled "." even where the display shows a decimal comma (de 0,1 · fr · es · nl ...).
   Now it shows the same separator the display uses: (1.5).toLocaleString(<html lang>).charAt(1).
2) Very large/small results switch to exponent form; that string kept the dot (de: 9.9999998e+15).
   Now it uses the page's separator too (9,9999998e+15). English pages are unchanged.
Only pages with the basic keypad (.disp + .kp). Idempotent."""
import os, sys
root = sys.argv[1]
MARK = 'id="hl-kp-dec"'
JS = ('<script ' + MARK + '>(function(){var b=document.querySelector(\'.kp button[data-k="."]\');if(!b)return;'
      'var c=(1.5).toLocaleString(document.documentElement.lang).charAt(1);if(c&&c!=="."){b.textContent=c;}'
      '})();</script>')
OLD = "return r.toExponential(8).replace(/\\.?0+e/,'e');"
NEW = "return r.toExponential(8).replace(/\\.?0+e/,'e').replace('.',(1.5).toLocaleString(LANG).charAt(1));"
n = m = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'): continue
        p = os.path.join(dp, f)
        try: s = open(p, encoding='utf-8').read()
        except Exception: continue
        if MARK in s or 'class="disp"' not in s or 'data-k=".">.</button>' not in s: continue
        s = s.replace('</body>', JS + '</body>', 1); n += 1
        if OLD in s and 'const LANG=' in s:
            s = s.replace(OLD, NEW, 1); m += 1
        open(p, 'w', encoding='utf-8').write(s)
print('calc decimal key label:', n, '· exponent separator:', m)
