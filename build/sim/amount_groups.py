"""숫자(금액·나이)만 다른 쪽 묶기 — patch_variants.py(합치기)와 similarity.py(여는 순서)가 같이 쓴다 (2026-12-26).
groups(root) → {'/us/mortgage/': ['100000.html', …]}  대표 쪽(index.html)에 표나 도구가 있고, 숫자만 다른 쪽이 5개 이상인 폴더만."""
import os, re

SKIP_DIR = {'today', 'exams', 'category', 'updates'}
# 합치지 않는 것: 대표 표에 없는 내용이 있거나 쪽마다 주제가 다름
SKIP = [r'^/us/live/', r'^/jp/nenmatsu/', r'^/jp/kakutei-shinkoku/',
        # 대표 쪽이 다른 쪽과 겹쳐 아직 닫혀 있음 → 대표 쪽 글을 먼저 다르게 고친 뒤 합칠 것
        r'^/fr/chomage/', r'^/in/emi/', r'^/jp/yachin/', r'^/uk/student-loan/']


def groups(root):
    out = {}
    for lang in sorted(os.listdir(root)):
        d = os.path.join(root, lang)
        if lang == 'ko' or not re.fullmatch(r'[a-z]{2,3}', lang) or not os.path.isdir(d):
            continue  # 한국어는 네이버에 열려 있어 제외
        for fam in sorted(os.listdir(d)):
            fd = os.path.join(d, fam); hub = f'/{lang}/{fam}/'; ix = os.path.join(fd, 'index.html')
            if fam in SKIP_DIR or not os.path.isfile(ix) or any(re.match(x, hub) for x in SKIP):
                continue
            t = {}
            for f in os.listdir(fd):
                if f.endswith('.html') and re.search(r'\d', f):
                    t.setdefault(re.sub(r'\d+(?:-\d+)*', '#', f), []).append(f)
            v = sorted(f for x in t.values() if len(x) >= 5 for f in x)
            if not v:
                continue
            with open(ix, encoding='utf-8', errors='ignore') as fh:
                hs = fh.read()
            if '<!--hl:moved-->' not in hs and ('<table' in hs or '<section class="app' in hs):
                out[hub] = v
    return out
