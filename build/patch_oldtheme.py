#!/usr/bin/env python3
"""옛 디자인(풀밭 초록·금색·강아지) 밑바탕 지우기 (2026-12-27).
새 디자인(hl-pro.css, rd.css)이 덮고 있어 평소엔 안 보이지만, 늦게 불러오면 초록 화면이 잠깐 비친다.
사용: python3 build/patch_oldtheme.py _site   (patch_minify 앞)"""
import glob, os, re, sys
root = sys.argv[1]
COL = {'#2F5520': '#3C3489', '#244419': '#26215C', '#C9A227': '#7C81D8', '#FFF8E7': '#FFFFFF', '#FFFCF4': '#FFFFFF', '#F6F1E3': '#F8F7FD', '#E6DFCB': '#E3E5F4', '#FBF3DE': '#F1F0FD', '#FFFDF6': '#FFFFFF', '#3E6B2C': '#5A54B8'}
for p in sorted(glob.glob(os.path.join(root, 'assets', 'hl-theme*.css')) + glob.glob(os.path.join(root, '*', 'assets', 'hl-theme*.css'))):
    fn = os.path.relpath(p, root)
    s = o = open(p, encoding='utf-8').read()
    s = re.sub(r'background:\s*var\(--hl-grass\) url\([^)]*felt\.svg\) repeat', 'background:#F8FAFC', s)
    s = re.sub(r'url\([^)]*/(?:pet-(?:retr|black|siam)|grass-pets|felt)\.svg\)', 'none', s)
    s = re.sub(r'(html body\s*\{\s*background-color:)\s*#2F5520', r'\1#F8FAFC', s, flags=re.I)
    for a, b in COL.items():
        s = re.sub(a, b, s, flags=re.I)
    if s != o and fn.endswith('hl-theme.css'):
        s += '\nhtml body::after{display:none!important}\n'  # 맨 아래 풀밭·동물 그림 자리
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    print('oldtheme:', fn, len(o), '->', len(s), '초록 남음', len(re.findall('#2F5520|#244419|felt|grass-pets', s, re.I)))
