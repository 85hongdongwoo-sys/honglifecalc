"""환율 계산기(/assets/fx.js) 금액 입력 읽기 고치기 — 배포 때 FX 단계 뒤에 실행 (2026-12-16).
Bug: num() turned a lone comma into a decimal point, so on English/Chinese/Japanese/Hindi/Malay pages "10,000" was
read as 10 and "1,000,000" as 1; on comma-decimal pages "1.000.000" was read as 1; full-width digits (１０００) gave 0.
Fix: full-width → ASCII; 万/亿 suffix (zh/ja); two or more of the same separator = thousands separators; a lone comma
is a thousands separator on pages whose language writes decimals with a point (C.lang not in the comma list),
a decimal comma elsewhere (unchanged). Also bumps the script URL (?v=2) on the generated fx pages so browsers reload it.
Usage: python3 build/patch_fx_num.py _site"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
js = os.path.join(root, 'assets', 'fx.js')
NEW = ("var num = function (id) { var s = String($(id).value || '').replace(/[\\uFF10-\\uFF19]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })"
       ".replace(/[\\uFF0C\\u3001]/g, ',').replace(/[\\uFF0E\\u3002]/g, '.').replace(/[\\s'\\u00A0\\u202F]/g, ''); var k = 1;"
       " if (/\\u4ebf$/.test(s)) { k = 1e8; s = s.slice(0, -1); } else if (/\\u4e07$/.test(s)) { k = 1e4; s = s.slice(0, -1); }"
       " var dc = /^(de|fr|es|it|nl|pt|pl|sv|nb|da|tr|id)$/.test(C.lang), nc = (s.match(/,/g) || []).length, nd = (s.match(/\\./g) || []).length;"
       " if (nc && nd) s = s.lastIndexOf(',') > s.lastIndexOf('.') ? s.replace(/\\./g, '').replace(',', '.') : s.replace(/,/g, '');"
       " else if (nc > 1 || (nc === 1 && !dc)) s = s.replace(/,/g, ''); else if (nd > 1) s = s.replace(/\\./g, ''); else s = s.replace(',', '.');"
       " var v = parseFloat(s) * k; return isFinite(v) ? v : 0; };")
OLD = re.compile(r"var num = function \(id\) \{ var s = String\(\$\(id\)\.value \|\| ''\)\.replace\(/\\s/g, ''\);.*?return isFinite\(v\) \? v : 0; \};")

n = 0
if os.path.isfile(js):
    s = open(js, encoding='utf-8').read()
    if 'uFF10' not in s:
        s2, k = OLD.subn(lambda m: NEW, s, count=1)
        if k:
            open(js, 'w', encoding='utf-8').write(s2)
            print('fx.js: num() fixed')
        else:
            print('fx.js: pattern not found, unchanged')
pages = 0
for cc in sorted(os.listdir(root)):  # fx pages live directly in /<cc>/
    d = os.path.join(root, cc)
    if not os.path.isdir(d):
        continue
    for f in os.listdir(d):
        p = os.path.join(d, f)
        if not f.endswith('.html') or not os.path.isfile(p):
            continue
        h = open(p, encoding='utf-8').read()
        if 'window.FXCFG' in h and '<script src="/assets/fx.js" defer>' in h:
            open(p, 'w', encoding='utf-8').write(h.replace('<script src="/assets/fx.js" defer>', '<script src="/assets/fx.js?v=2" defer>', 1))
            pages += 1
print('fx pages pointed to fixed fx.js:', pages)
