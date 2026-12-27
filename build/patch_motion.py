#!/usr/bin/env python3
"""어려운 공식 쪽 맨 아래에 매님 움직이는 그래프 하나 더 (원래 원형·막대 그림은 그대로) (2026-12-27).
사용: python3 build/patch_motion.py _site   (patch_money.py 다음, patch_minify.py 앞)"""
import hashlib, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
BTN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'overlay/assets/quake3d/motion-btn.js')
PAGES = {'science/thin-lens-equation-calculator': 'lens', 'science/harmonic-wave-equation-calculator': 'wave', 'math/exponential-growth-calculator': 'exp',
         'math/triangle-calculator': 'tri', 'science/beam-deflection-calculator': 'beam'}
NEED = {'lens': {'f', 'dob', 'ho'}, 'wave': {'am', 'lam', 'fr', 'ph', 'dr'}, 'exp': {'x0', 'r', 't', 'md'}, 'tri': {'a', 'b', 'c'}, 'beam': {'ty', 'P', 'Lb', 'E', 'I'}}
v = hashlib.sha256(open(BTN, 'rb').read()).hexdigest()[:10]; n = 0
for l in ('en', 'ko', 'jp', 'tw', 'ru'):
    for u, k in PAGES.items():
        p = os.path.join(ROOT, l, u + '.html')
        if (l not in ('en', 'ko') and k != 'tri') or not os.path.isfile(p): continue
        s = open(p, encoding='utf-8').read(); ids = set(re.findall(r'<(?:input|select)[^>]*\bid="(\w+)"', s))
        if 'motion-btn.js' in s: n += 1; continue
        if not NEED[k] <= ids or 'id="out"' not in s or '</body>' not in s: print('motion: 칸이 다름', p); continue
        i = s.rfind('</body>'); open(p, 'w', encoding='utf-8').write(s[:i] + '<script src="/assets/quake3d/motion-btn.js?v=%s" data-mw="%s" defer></script>' % (v, k) + s[i:]); n += 1
print('motion: %d pages' % n)
