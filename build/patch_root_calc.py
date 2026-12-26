"""Wurzel-/Potenzrechner (22 Sprachen): drei Fehler der gemeinsamen Rechenformel — beim Deploy ausgeführt (2026-12-02).
1) √0 zeigte "√0 ≈ 0" statt 0.  2) In Sprachen mit Punkt als Tausendertrennzeichen (de, es, it, ...) wurde "1.000"
als 1 gelesen; der Rechner selbst zeigt 2^10 als "1.024" an. Nur Eingaben der Form 1.000 / 12.345.678 werden jetzt als
Tausender gelesen.  3) Negative Basis / Bruch-Exponent wurden als "-8^2/3" angezeigt; jetzt "(-8)^(2/3)".
Nur Dateien mit 'function sqs(n)'. Usage: python3 build/patch_root_calc.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = [
    ("else if(Number.isInteger(x)&&x<=1e12){const [o,r]=sqs(x);",
     "else if(x==0)rows.push(['√0','0','t']);else if(Number.isInteger(x)&&x<=1e12){const [o,r]=sqs(x);"),
    ("const v=parseFloat(s);return isFinite(v)?v:NaN};",
     "if(/^-?\\d{1,3}(\\.\\d{3})+$/.test(s)&&(1e6).toLocaleString(LANG).indexOf('.')>0)s=s.replace(/\\./g,'');const v=parseFloat(s);return isFinite(v)?v:NaN};"),
    ("rows.push([F(b)+'^'+$('pe').value.trim(),",
     "rows.push([(b<0?'('+F(b)+')':F(b))+'^'+(_e=>/[\\/\\-−]/.test(_e)?'('+_e+')':_e)($('pe').value.trim()),"),
]
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if 'function sqs(n)' not in s:
            continue
        t = s
        for a, b in FIX:
            if b not in t:
                t = t.replace(a, b, 1)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
print('root calc fixed', n)
